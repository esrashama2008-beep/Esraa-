# وحدة إدارة المشاركين ومعالجة البيانات
# هذه الوحدة مسؤولة عن عمليات تحميل وحفظ بيانات البطولة في ملف بصيغة JSON
import json
import os

# تعريف اسم الملف الذي سيتم تخزين البيانات فيه
DATA_FILE = "data.json"


# وظيفة مخصصة لتحميل البيانات من القرص الصلب
# في حال عدم وجود الملف، يتم إرجاع هيكل بيانات فارغ للبدء من جديد
def load_data():
    # التحقق من وجود الملف في المسار المحدد
    if not os.path.exists(DATA_FILE):
        return {"individuals": [], "teams": []}
    try:
        # فتح الملف بترميز UTF-8 لدعم اللغة العربية في التعليقات
        with open(DATA_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    except json.JSONDecodeError:
        # في حال وجود خطأ في تنسيق JSON، يتم إرجاع بيانات فارغة لتجنب التوقف
        return {"individuals": [], "teams": []}


# وظيفة مخصصة لحفظ البيانات في ملف JSON
def save_data(data):
    # فتح الملف في وضع الكتابة (سيقوم بإنشاء ملف جديد أو مسح القديم)
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        # حفظ البيانات مع استخدام مسافات بادئة لجعل الملف مقروءاً
        json.dump(data, f, indent=4)


# الفئة البرمجية الرئيسية المسؤولة عن إدارة منطق المشاركين
class ParticipantManager:
    def __init__(self):
        # تحميل البيانات الحالية عند تهيئة الكائن للعمل
        self.data = load_data()

    def _save(self):
        # وظيفة داخلية وسيطة لاستدعاء دالة حفظ البيانات وتحديث الملف
        save_data(self.data)

    def register_individual(self, name):
        """تسجيل مشارك فردي جديد في النظام"""
        # تنظيف الاسم من المسافات الزائدة قبل وبعد النص
        name = name.strip()

        # التحقق من أن حقل الاسم يحتوي على قيم فعلية
        if not name:
            return False, "Error: Name cannot be empty."

        # التحقق من القيد البرمجي: الحد الأقصى للأفراد هو 20 مشاركاً
        if len(self.data["individuals"]) >= 20:
            return False, "Error: Maximum number of individuals (20) reached."

        # فحص وجود الاسم مسبقاً لضمان عدم التكرار
        for ind in self.data["individuals"]:
            if ind["name"].lower() == name.lower():
                return False, f"Error: Participant '{name}' is already registered."

        # إضافة سجل المشارك الجديد مع الهيكل الافتراضي للبيانات
        self.data["individuals"].append(
            {
                "name": name,
                "events": [],
                "completed_events": 0,
                "total_score": 0,
                "event_scores": {},
            }
        )
        # مزامنة التغييرات المضافة مع الملف المخزن على القرص
        self._save()
        return True, f"Success: Participant '{name}' registered."

    def register_team(self, name, members):
        """تسجيل فريق جديد مع قائمة أعضائه الخمسة"""
        # إزالة الفراغات غير الضرورية من اسم الفريق
        name = name.strip()

        # التأكد من كتابة اسم للفريق
        if not name:
            return False, "Error: Team name cannot be empty."

        # التحقق من سعة الفرق الكلية (4 فرق كحد أقصى)
        if len(self.data["teams"]) >= 4:
            return False, "Error: Maximum number of teams (4) reached."

        # البحث في أسماء الفرق المسجلة لتجنب التكرار
        for team in self.data["teams"]:
            if team["name"].lower() == name.lower():
                return False, f"Error: Team '{name}' is already registered."

        # تصفية قائمة الأعضاء لإزالة أي أسماء فارغة أو مسافات فقط
        valid_members = [m.strip() for m in members if m.strip()]

        # شرط أساسي: يجب أن يتكون الفريق من 5 أعضاء تماماً
        if len(valid_members) != 5:
            return False, "Error: Team must have exactly 5 members."

        # إنشاء الكائن الخاص بالفريق وإضافته لمجموعة الفرق
        self.data["teams"].append(
            {
                "name": name,
                "members": valid_members,
                "events": [],
                "completed_events": 0,
                "total_score": 0,
                "event_scores": {},
            }
        )
        # استدعاء ملف الحفظ لتثبيت البيانات الجديدة
        self._save()
        return True, f"Success: Team '{name}' registered."

    def get_participant_names(self, is_team=False):
        """استرجاع قائمة بأسماء كافة المشاركين حسب نوعهم"""
        key = "teams" if is_team else "individuals"
        return [p["name"] for p in self.data[key]]

    def get_participant(self, name, is_team=False):
        """البحث عن بيانات مشارك معين واسترجاع سجله الكامل"""
        key = "teams" if is_team else "individuals"
        for p in self.data[key]:
            if p["name"].lower() == name.lower():
                return p
        return None

    def add_event(self, name, event_name, is_team=False):
        """ربط فعالية معينة بسجل مشارك معين"""
        participant = self.get_participant(name, is_team)
        if not participant:
            return False, "Error: Participant not found."

        # التحقق من الحد الأقصى للمشاركة في الفعاليات لكل شخص أو فريق (5 فعاليات)
        if len(participant["events"]) >= 5:
            return False, "Error: Maximum of 5 events reached."

        # إضافة اسم الفعالية إلى قائمة الفعاليات الخاصة بالمشارك
        participant["events"].append(event_name)
        # حفظ التعديل الجديد في الملف
        self._save()
        return True, f"Success: Event '{event_name}' added."

    def get_available_events_for_participant(self, name, is_team=False):
        """استرجاع قائمة بالفعاليات التي اختارها المشارك ولم ينهها بعد"""
        participant = self.get_participant(name, is_team)
        if not participant:
            return []

        # استخراج أسماء الفعاليات التي تم رصد درجات لها
        completed = participant["event_scores"].keys()
        # تصفية القائمة الأصلية للفعاليات المختارة
        return [ev for ev in participant["events"] if ev not in completed]

    def update_score(self, name, event_name, score, is_team=False):
        """تسجيل الدرجة النهائية لمشارك في فعالية معينة وتعديل الإحصائيات"""
        participant = self.get_participant(name, is_team)
        if not participant:
            return False, "Error: Participant not found."

        if event_name not in participant["events"]:
            participant["events"].append(event_name)

        # التأكد من أن الدرجة لم تُرصد مسبقاً لتجنب التكرار
        if event_name in participant["event_scores"]:
            return False, "Error: Score already recorded for this event."

        # تخزين الدرجة في سجل الفعاليات المنجزة
        participant["event_scores"][event_name] = score
        # زيادة عداد الفعاليات المنجزة
        participant["completed_events"] += 1
        # إضافة الدرجة الحالية إلى إجمالي النقاط
        participant["total_score"] += score
        # مزامنة كافة التعديلات مع ملف البيانات
        self._save()
        return (
            True,
            f"Success: Score updated. Total: {participant['total_score']} pts.",
        )

    def get_rankings(self):
        """تجهيز قائمة الترتيب المفرزة للأفراد والفرق بناءً على مجموع النقاط"""
        # تصفية المشاركين الذين أنهوا فعالية واحدة على الأقل
        inds = [p for p in self.data["individuals"] if p["completed_events"] > 0]
        teams = [p for p in self.data["teams"] if p["completed_events"] > 0]

        # ترتيب القوائم تنازلياً حسب إجمالي النقاط
        inds = sorted(inds, key=lambda x: x["total_score"], reverse=True)
        teams = sorted(teams, key=lambda x: x["total_score"], reverse=True)
        return inds, teams

    def clear_all_data(self):
        """تصفير كافة بيانات البطولة وحذف كافة السجلات المسجلة"""
        self.data = {"individuals": [], "teams": []}
        self._save()
        return True, "Success: All tournament data cleared."

    def get_stats(self):
        """الحصول على إحصائيات سريعة حول أعداد المسجلين في البطولة"""
        return {
            "individuals_count": len(self.data["individuals"]),
            "teams_count": len(self.data["teams"]),
        }
