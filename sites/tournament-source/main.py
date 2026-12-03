# البرنامج الرئيسي للبطولة
# استيراد المكتبات اللازمة للواجهات الرسومية والمنطق البرمجي
import customtkinter as ctk
from tkinter import messagebox
from participants import ParticipantManager
from events import EventManager
import random
import time
from googletrans import Translator

# إعداد المظهر العام للتطبيق (وضع ليلي وثيم أزرق)
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")


class TournamentApp(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.current_event = None
        self.current_question_index = 0
        self.translator = Translator()
        self.current_lang = "en"

        # إعدادات النافذة الرئيسية
        self.title("Tournament Management System")
        self.geometry("1000x700")

        # ربط الكلاسات المسؤولة عن البيانات والفعاليات
        self.participant_manager = ParticipantManager()
        self.event_manager = EventManager()

        # متغيرات الحالة للتطبيق
        self.current_frame = None
        self.current_user = None
        self.is_team = False

        # بنبدأ بصفحة تسجيل الدخول
        self.show_login_page()

    def clear_frame(self):
        """دالة أساسية لتظيف الشاشة قبل التنقل بين الصفحات"""
        # إذا كان في "فريم" حالي موجود على الشاشة، بنقوم بحذفه
        if self.current_frame:
            self.current_frame.destroy()
            # مهم جداً عشان ما تتراكم العناصر فوق بعضها

    def show_login_page(self):
        """الصفحة الأولى: الترحيب وخيارات الدخول"""
        self.clear_frame()  # تنظيف الشاشة من أي عناصر سابقة
        self.current_frame = ctk.CTkFrame(self)
        self.current_frame.pack(fill="both", expand=True, padx=40, pady=40)

        # عرض العنوان الرئيسي في أعلى الصفحة بخط عريض وجذاب
        lbl_title = ctk.CTkLabel(
            self.current_frame,
            text="🏆 Grand Championship 🏆",
            font=("Helvetica", 36, "bold"),
            text_color="#3a86ff",
        )
        lbl_title.pack(pady=(50, 40))

        # زر لبدء عملية تسجيل مسجل جديد (فرد أو فريق)
        btn_start = ctk.CTkButton(
            self.current_frame,
            text="Start New Registration",
            font=("Helvetica", 18, "bold"),
            height=50,
            width=300,
            command=self.show_role_selection,  # الانتقال لصفحة تحديد الدور
            fg_color="#06d6a0",  # استخدام اللون الأخضر للإشارة إلى البدء والاستمرار
            hover_color="#05b386",  # درجة لونية أغمق تظهر عند مرور مؤشر الفأرة
        )
        btn_start.pack(pady=10)

        # زر مخصص لعرض قوائم المتصدرين والنتائج الحالية للبطولة
        btn_results = ctk.CTkButton(
            self.current_frame,
            text="View Leaderboards",
            font=("Helvetica", 18, "bold"),
            height=50,
            width=300,
            command=self.show_results_page,  # الانتقال لصفحة النتائج
            fg_color="#3a86ff",  # اللون الأزرق الأساسي للنتائج
            hover_color="#2a6acc",
        )
        btn_results.pack(pady=10)

        ctk.CTkLabel(
            self.current_frame,
            text="— Admin Actions —",
            font=("Helvetica", 12),
            text_color="gray",
        ).pack(pady=(30, 5))

        btn_reset = ctk.CTkButton(
            self.current_frame,
            text="Reset All Data",
            font=("Helvetica", 14),
            height=35,
            width=200,
            command=self.confirm_reset,
            fg_color="#ef476f",
            hover_color="#d6345a",
        )
        btn_reset.pack(pady=5)
        btn_translate = ctk.CTkButton(
          self.current_frame,
          text="Translate / ترجمة",
          command=self.translate_ui,
         fg_color="gray"
       )
        btn_translate.pack(pady=10)
        
       
    def translate_ui(self):
       self.current_lang = "ar" if self.current_lang == "en" else "en"
     
       self.translate_current_page()
    def translate_current_page(self):

      if self.current_lang != "ar":
        return

      for widget in self.current_frame.winfo_children():
        try:
            text = widget.cget("text")
            if text:
                translated = self.translator.translate(text, dest="ar").text
                widget.configure(text=translated)
        except:
            pass  
    def confirm_reset(self):
        if messagebox.askyesno(
            "Confirm Reset",
            "Are you sure you want to delete ALL data? This cannot be undone.",
        ):
            success, msg = self.participant_manager.clear_all_data()
            messagebox.showinfo("Reset", msg)
            self.show_login_page()
            self.translate_current_page()
            
    def show_role_selection(self):
        """الصفحة الثانية: تحديد إذا كان المشارك فرد أو فريق"""
        self.clear_frame()
        self.current_frame = ctk.CTkFrame(self)
        self.current_frame.pack(fill="both", expand=True, padx=40, pady=40)
        
        # عرض سؤال للمستخدم لتحديد فئة المشاركة
        lbl_title = ctk.CTkLabel(
            self.current_frame,
            text="How would you like to participate?",
            font=("Helvetica", 32, "bold"),
        )
        lbl_title.pack(pady=50)
        self.translate_current_page()

        # زر لاختيار فئة المشاركين الأفراد
        btn_ind = ctk.CTkButton(
            self.current_frame,
            text="👤 Individual",
            font=("Helvetica", 20),
            height=100,
            width=300,
            command=lambda: self.show_registration_page(
                False
            ),  # تمرير False للإشارة إلى عدم وجود فريق
        )
        btn_ind.pack(pady=20)

        # زر لاختيار فئة الفرق الجماعية
        btn_team = ctk.CTkButton(
            self.current_frame,
            text="👥 Team (5 Members)",
            font=("Helvetica", 20),
            height=100,
            width=300,
            command=lambda: self.show_registration_page(
                True
            ),  # تمرير True للإشارة إلى أن المشاركة كفريق
        )
        btn_team.pack(pady=20)

        # زر الرجوع إلى صفحة تسجيل الدخول الرئيسية
        btn_back = ctk.CTkButton(
            self.current_frame,
            text="Back to Menu",
            command=self.show_login_page,
            fg_color="gray",  # اللون الرمادي يشير إلى وظيفة ثانوية للزر
        )
        btn_back.pack(pady=20)

    def show_registration_page(self, is_team):
        """عرض صفحة تسجيل البيانات لجمع معلومات المشارك الجديد"""
        self.clear_frame()  # تنظيف الشاشة قبل البدء برسم العناصر الجديدة
        self.current_frame = ctk.CTkFrame(self)
        self.current_frame.pack(fill="both", expand=True, padx=40, pady=40)

        # تحديد عنوان الصفحة بناءً على نوع المشاركة المختارة
        title = "Register New Team" if is_team else "Register New Participant"
        lbl_title = ctk.CTkLabel(
            self.current_frame, text=title, font=("Helvetica", 28, "bold")
        )
        lbl_title.pack(pady=20)

        # ملصق توضيحي لطلب إدخال الاسم
        lbl_name = ctk.CTkLabel(
            self.current_frame,
            text="Enter Name:" if not is_team else "Enter Team Name:",
            font=("Helvetica", 16),
        )
        lbl_name.pack(pady=5)

        # حقل إدخال نصي لاستقبال الاسم من المستخدم
        entry_name = ctk.CTkEntry(self.current_frame, width=350, font=("Helvetica", 14))
        entry_name.pack(pady=5)

        member_entries = []  # قائمة لتخزين حقول إدخال أسماء أعضاء الفريق
        if is_team:
            # تنبيه المستخدم بضرورة إدخال أسماء 5 أعضاء للفريق
            ctk.CTkLabel(
                self.current_frame,
                text="Members (Exactly 5):",
                font=("Helvetica", 14),
            ).pack(pady=(15, 5))
            # إنشاء 5 حقول إدخال باستخدام حلقة تكرارية لتبسيط الكود
            for i in range(5):
                entry_mem = ctk.CTkEntry(
                    self.current_frame, width=350, placeholder_text=f"Member {i+1} Name"
                )
                entry_mem.pack(pady=2)
                member_entries.append(
                    entry_mem
                )  # حفظ المرجع لكل حقل لاستخدامه عند الحفظ

        def submit():
            """فانكشن معالجة البيانات لما المستخدم يضغط على الزر"""
            name = entry_name.get().strip()  # بنجيب الاسم وبنشيل الفراغات الزائدة
            if not name.isalpha():
               messagebox.showerror("Invalid Name", "Name must contain letters only (no numbers).")
               return
            if is_team:
                # لو فريق، بنقرأ كل أسماء الأعضاء من الـ entries اللي عملناها
                members = [m.get().strip() for m in member_entries]
                for member in members:
                   if not member.isalpha():
                        messagebox.showerror("Invalid Member Name", "Member names must contain letters only.")
                        return
                success, msg = self.participant_manager.register_team(name, members)
            else:
                # لو فرد، بنسجله كفرد في المنيجر
                success, msg = self.participant_manager.register_individual(name)

            if success:
                # في حال نجاح التسجيل، يتم الانتقال لصفحة التحكم الرئيسية للمشارك
                self.current_user = name
                self.is_team = is_team
                self.show_dashboard()
            else:
                # في حال وجود خطأ في البيانات المدخلة، يتم تنبيه المستخدم بها
                messagebox.showerror("Registration Error", msg)

        # زر تأكيد عملية التسجيل والانتقال للخطوة التالية
        btn_submit = ctk.CTkButton(
            self.current_frame,
            text="Finalize Registration",
            font=("Helvetica", 18),
            command=submit,
            fg_color="#06d6a0",
        )
        btn_submit.pack(pady=30)

        # زر للرجوع للخلف لتغيير فئة المشاركة
        btn_back = ctk.CTkButton(
            self.current_frame,
            text="Back",
            command=self.show_role_selection,
            fg_color="gray",
        )
        btn_back.pack(pady=5)
        self.translate_current_page()

    def show_dashboard(self):
        """عرض لوحة التحكم الرئيسية للمشارك والتي تلخص حالته في البطولة"""
        self.clear_frame()  # تنظيف الإطار الحالي
        self.current_frame = ctk.CTkFrame(self)
        self.current_frame.pack(fill="both", expand=True, padx=20, pady=20)

        # استقصاء بيانات المشارك والإحصائيات من مدير المشاركين
        participant = self.participant_manager.get_participant(
            self.current_user, self.is_team
        )
        stats = self.participant_manager.get_stats()

        # إعداد منطقة الترويسة العلوية التي تعرض الترحيب والإحصائيات
        header_frame = ctk.CTkFrame(self.current_frame, fg_color="transparent")
        header_frame.pack(fill="x", padx=10, pady=(10, 0))

        # عرض رسالة ترحيبية للمستخدم الحالي
        lbl_welcome = ctk.CTkLabel(
            header_frame,
            text=f"Welcome, {self.current_user}",
            font=("Helvetica", 24, "bold"),
            text_color="#ffd166",  # استخدام اللون الذهبي لإضفاء التميز
        )
        lbl_welcome.pack(side="left")

        # عرض أعداد المسجلين الكلية في البطولة لتحفيز المنافسة
        stats_text = f"Tournament: {stats['individuals_count']}/20 Inds , {stats['teams_count']}/4 Teams"
        lbl_stats = ctk.CTkLabel(
            header_frame, text=stats_text, font=("Helvetica", 16, "bold")
        )
        lbl_stats.pack(side="right")

        # عرض شريط التقدم للفعاليات المنجزة من أصل 5 كحد أقصى
        prog_text = f"Event Progress: {participant['completed_events']}/5"
        lbl_prog = ctk.CTkLabel(
            self.current_frame,
            text=prog_text,
            font=("Helvetica", 18, "bold"),
            fg_color="transparent",
        )
        lbl_prog.pack(pady=(20, 10))

        # Events List (Scrollable to support > 5 events)
        scroll_frame = ctk.CTkScrollableFrame(
            self.current_frame, fg_color="transparent", height=450
        )
        scroll_frame.pack(fill="both", expand=True, padx=50)

        events_list = participant["events"]
        completed_scores = participant["event_scores"]

        # Show at least 5 slots (or more if user selected more)
        num_slots = max(5, len(events_list))

        TEAL_COLOR = "#42bfcc"
        PURPLE_COLOR = "#9c27b0"

        for i in range(num_slots):
            if i < len(events_list):
                ev_name = events_list[i]
                if ev_name in completed_scores:
                    max_pts = len(self.event_manager.get_questions(ev_name))
                    if ev_name == "Information Technology":
                        max_pts = 20
                    btn_text = (
                        f"{ev_name} (Score: {completed_scores[ev_name]}/{max_pts})"
                    )
                    cmd = lambda e=ev_name: None  # Already completed
                else:
                    btn_text = ev_name
                    cmd = lambda e=ev_name: self.start_event(e)
            else:
                # في حال وجود خانات شاغرة، يتم إظهار زر لاختيار فعالية جديدة
                btn_text = "Select Event"
                cmd = self.show_event_grid

            btn = ctk.CTkButton(
                scroll_frame,
                text=btn_text,
                command=cmd,
                font=("Helvetica", 20, "bold"),
                height=60,
                fg_color=TEAL_COLOR,
                hover_color="#36a3ad",
                text_color="black",
                corner_radius=20,
            )
            btn.pack(fill="x", pady=10)

        # زر لتسجيل الخروج والرجوع للصفحة الرئيسية
        btn_logout = ctk.CTkButton(
           self.current_frame,
           text="Back to Menu",
           command=self.try_go_to_menu,
           fg_color=PURPLE_COLOR,
           hover_color="#7b1fa2",
           font=("Helvetica", 24, "bold"),
           width=200,
           height=45,
           corner_radius=10,
    )
        btn_logout.pack(pady=20)
        self.translate_current_page()

    def show_event_grid(self):
        """عرض شبكة اختيار الفعاليات المتاحة للمشارك"""
        self.clear_frame()  # تنظيف الشاشة
        self.current_frame = ctk.CTkFrame(self)
        self.current_frame.pack(fill="both", expand=True, padx=40, pady=40)

        # عرض عنوان الصفحة لتوجيه المستخدم للاختيار
        lbl_title = ctk.CTkLabel(
            self.current_frame,
            text="Choose Your Next Event",
            font=("Helvetica", 32, "bold"),
        )
        lbl_title.pack(pady=20)
        self.translate_current_page()

        available_events = self.event_manager.get_event_names(self.is_team)
        participant = self.participant_manager.get_participant(
            self.current_user, self.is_team
        )
        current_events = participant["events"]

        grid_frame = ctk.CTkScrollableFrame(
            self.current_frame, width=900, height=500, fg_color="transparent"
        )
        grid_frame.pack(fill="both", expand=True)

        TEAL_COLOR = "#42bfcc"

        # عرض الفعاليات المتاحة (4 أعمدة كما في التصميم)
        for idx, name in enumerate(available_events):
            row = idx // 4
            col = idx % 4

            # لو الفعالية مختارة من قبل، بنخلي الزر غير مفعل
            state = "normal"
            if name in current_events:
                state = "disabled"

            btn = ctk.CTkButton(
                grid_frame,
                text=name,
                font=("Helvetica", 16, "bold"),
                width=200,
                height=180,
                state=state,
                fg_color=TEAL_COLOR,
                hover_color="#36a3ad",
                text_color="white",
                corner_radius=0,  # Squared as per screenshot
                command=lambda n=name: self.add_event_to_user(n),
            )
            btn.grid(row=row, column=col, padx=15, pady=15)

        btn_back = ctk.CTkButton(
            self.current_frame,
            text="Back",
            command=self.show_dashboard,
            fg_color="gray",
        )
        btn_back.pack(pady=20)

    def add_event_to_user(self, event_name):
        """ربط الفعالية المختارة بسجل المستخدم الحالي"""
        success, msg = self.participant_manager.add_event(
            self.current_user, event_name, self.is_team
        )
        if success:
            # في حال النجاح، يتم الانتقال التلقائي للوحة التحكم لرؤية الفعالية في القائمة
            self.show_dashboard()
        else:
            # في حال تجاوز الحد الأقصى (5 فعاليات)، يتم إظهار رسالة خطأ بالإنجليزية
            messagebox.showerror("Selection Limit", msg)

    def start_event(self, event_name):
        """عرض صفحة التعليمات الخاصة بالفعالية المختارة قبل البدء الفعلي"""
        self.clear_frame()
        self.current_frame = ctk.CTkFrame(self)
        self.current_frame.pack(fill="both", expand=True, padx=40, pady=40)

        # جلب نص التعليمات من مدير الفعاليات
        instructions = self.event_manager.get_instructions(event_name)

        # عرض اسم الفعالية بشكل بارز
        lbl_title = ctk.CTkLabel(
            self.current_frame,
            text=f"Event: {event_name}",
            font=("Helvetica", 28, "bold"),
            text_color="#3a86ff",
        )
        lbl_title.pack(pady=20)
        self.translate_current_page()

        lbl_instr_head = ctk.CTkLabel(
            self.current_frame, text="Instructions:", font=("Helvetica", 20, "bold")
        )
        lbl_instr_head.pack(pady=10)

        lbl_instr = ctk.CTkLabel(
            self.current_frame,
            text=instructions,
            font=("Helvetica", 18),
            wraplength=700,
        )
        lbl_instr.pack(pady=30)

        warn_lbl = ctk.CTkLabel(
            self.current_frame,
            text="⚠️ You have 15 seconds per question!",
            font=("Helvetica", 16, "bold"),
            text_color="#ef476f",
        )
        warn_lbl.pack(pady=10)

        btn_go = ctk.CTkButton(
            self.current_frame,
            text="I'm Ready - Start!",
            font=("Helvetica", 20, "bold"),
            height=60,
            width=250,
            fg_color="#06d6a0",
            command=lambda: self.run_quiz_logic(event_name),
        )
        btn_go.pack(pady=40)

    def run_quiz_logic(self, event_name):
        """تحديد نوع اللعبة (اختيار من متعدد أو لعبة الذاكرة)"""
        if event_name == "Memory/Matching Game":
            self.start_card_match_game()
            return

        # إعداد أسئلة الكويز
        questions = self.event_manager.get_questions(event_name)
        self.question_index = 0
        self.current_score = 0
        self.event_questions = questions
        self.active_event_name = event_name
        self.timer_id = None
        self.play_question()

    def start_card_match_game(self):
        """تحضير لعبة الذاكرة (Memory Game)"""
        self.clear_frame()
        self.current_frame = ctk.CTkFrame(self)
        self.current_frame.pack(fill="both", expand=True, padx=40, pady=40)

        # تجهيز الكروت وخلطها بشكل عشوائي
        letters = self.event_manager.get_matching_letters()
        self.game_cards = letters * 2
        random.shuffle(self.game_cards)

        self.card_buttons = []
        self.flipped_indices = []
        self.matched_indices = []
        self.active_event_name = "Memory/Matching Game"

        # إعداد مؤقت تنازلي للعبة (30 ثانية لكل الجلسة)
        self.time_left = 30
        self.lbl_timer = ctk.CTkLabel(
            self.current_frame,
            text=f"Time Left: {self.time_left}s",
            font=("Helvetica", 18, "bold"),
            text_color="#ef476f",
        )
        self.lbl_timer.pack(pady=10)

        grid_frame = ctk.CTkFrame(self.current_frame)
        grid_frame.pack(pady=20)

        # إنشاء أزرار الكروت
        for i in range(len(self.game_cards)):
            btn = ctk.CTkButton(
                grid_frame,
                text="?",
                width=80,
                height=100,
                font=("Helvetica", 24, "bold"),
                fg_color="#3a86ff",
                command=lambda idx=i: self.flip_card(idx),
            )
            row = i // 4
            col = i % 4
            btn.grid(row=row, column=col, padx=10, pady=10)
            self.card_buttons.append(btn)

        def update_timer():
            """وظيفة داخلية لتحديث عداد الوقت كل ثانية"""
            if self.time_left > 0 and len(self.matched_indices) < len(self.game_cards):
                self.time_left -= 1
                self.lbl_timer.configure(text=f"Time Left: {self.time_left}s")
                self.timer_id = self.after(1000, update_timer)
            elif self.time_left <= 0:
                # في حال انتهاء الوقت، يتم الانتقال لإنهاء اللعبة وحساب ما تم إيجاده
                self.finish_card_game(timeout=True)

        self.timer_id = self.after(1000, update_timer)

    def flip_card(self, idx):
        """المنطق البرمجي لقلب الكرت"""
        if (
            idx in self.matched_indices
            or idx in self.flipped_indices
            or len(self.flipped_indices) >= 2
        ):
            return

        # إظهار الحرف وتغيير لون الكرت
        self.card_buttons[idx].configure(text=self.game_cards[idx], fg_color="#ffd166")
        self.flipped_indices.append(idx)

        if len(self.flipped_indices) == 2:
            # تغطية الأزرار لفترة بسيطة عشان اللاعب يشوف الكرتين
            for btn in self.card_buttons:
                btn.configure(state="disabled")
            self.after(1000, self.check_card_match)

    def check_card_match(self):
        """التأكد إذا الكرتين المقلوبين متشابهين"""
        idx1, idx2 = self.flipped_indices
        if self.game_cards[idx1] == self.game_cards[idx2]:
            # لو تطابقوا، بنغير اللون للأخضر وبنثبتهم
            self.card_buttons[idx1].configure(fg_color="#06d6a0", state="disabled")
            self.card_buttons[idx2].configure(fg_color="#06d6a0", state="disabled")
            self.matched_indices.extend([idx1, idx2])
            if len(self.matched_indices) == len(self.game_cards):
                # لو خلصنا كل الكروت بننهي اللعبة
                self.finish_card_game()
        else:
            # لو ما تطابقوا، بنرجع نخفيهم
            self.card_buttons[idx1].configure(text="?", fg_color="#3a86ff")
            self.card_buttons[idx2].configure(text="?", fg_color="#3a86ff")

        self.flipped_indices = []
        # إعادة تفعيل الأزرار اللي لسا ما انوجدت أزواجها
        for i, btn in enumerate(self.card_buttons):
            if i not in self.matched_indices:
                btn.configure(state="normal")

    def finish_card_game(self, timeout=False):
        """نهاية لعبة الذاكرة وحساب النقاط"""
        if self.timer_id:
            self.after_cancel(self.timer_id)

        score = 0
        if not timeout:
            # حساب النقاط بناءً على عامل السرعة (وقت متبقي أكثر = نقاط أكثر)
            score = min(10, max(1, int(self.time_left / 3) + 1))
            msg = f"Excellent! Completed with {self.time_left}s left. Score: {score}/10"
        else:
            # في حال انتهاء الوقت، يتم رصد نقطة واحدة لكل زوج متطابق تم اكتشافه
            score = len(self.matched_indices) // 2
            msg = f"Time's up! You found {score} pairs. Score: {score}/10"

        # تسجيل النتيجة في قاعدة البيانات عبر مدير المشاركين
        self.participant_manager.update_score(
            self.current_user, self.active_event_name, score, self.is_team
        )
        # إظهار رسالة النتيجة النهائية بالإنجليزية
        messagebox.showinfo("Game Over", msg)
        self.show_dashboard()

    def play_question(self):
        """عرض السؤال الحالي وخياراته"""
        self.clear_frame()
        if self.timer_id:
            self.after_cancel(self.timer_id)
            self.timer_id = None

        self.current_frame = ctk.CTkFrame(self)
        self.current_frame.pack(fill="both", expand=True, padx=40, pady=40)

        # فحص إذا خلصت الأسئلة
        if self.question_index >= len(self.event_questions):
            self.finish_event()
            return

        q_data = self.event_questions[self.question_index]

        # ضبط مؤقت لكل سؤال (15 ثانية) لجعل التحدي أكثر إثارة
        self.time_left = 15
        self.lbl_timer = ctk.CTkLabel(
            self.current_frame,
            text=f"Time Left: {self.time_left}s",
            font=("Helvetica", 18, "bold"),
            text_color="#ef476f",
        )
        self.lbl_timer.pack(pady=10, anchor="ne", padx=40)

        ctk.CTkLabel(
            self.current_frame,
            text=f"{self.active_event_name}",
            font=("Helvetica", 14, "italic"),
        ).pack(pady=5)

        # عرض نص السؤال الحالي بخط بارز وواضح
        lbl_q = ctk.CTkLabel(
            self.current_frame,
            text=f"Q{self.question_index + 1}: {q_data['q']}",
            font=("Helvetica", 22, "bold"),
            wraplength=800,
        )
        lbl_q.pack(pady=40)
        self.translate_current_page()

        self.answer_var = ctk.StringVar(value="")

        def on_timeout():
            """الإجراء المتبع عند انتهاء الوقت المحدد للسؤال دون إجابة"""
            messagebox.showwarning(
                "Time Out", "Time is up! Moving to the next question."
            )
            self.question_index += 1
            self.play_question()

        def update_timer():
            """تحديث عداد الوقت للسؤال كل ثانية"""
            if self.time_left > 0:
                self.time_left -= 1
                self.lbl_timer.configure(text=f"Time Left: {self.time_left}s")
                self.timer_id = self.after(1000, update_timer)
            else:
                on_timeout()

        self.timer_id = self.after(1000, update_timer)

        # إنشاء خيارات الإجابة أزرار راديو (Radio Buttons)
        for opt in q_data["opts"]:
            rb = ctk.CTkRadioButton(
                self.current_frame,
                text=opt,
                variable=self.answer_var,
                value=opt,
                font=("Helvetica", 18),
            )
            rb.pack(pady=10, anchor="w", padx=200)

        def next_q():
            """وظيفة للتحقق من الإجابة المختارة ثم الانتقال للسؤال التالي"""
            if not self.answer_var.get():
                messagebox.showwarning("Warning", "Please select an answer!")
                return

            if self.timer_id:
                self.after_cancel(self.timer_id)
                self.timer_id = None

            # فحص إذا الجواب صح
            if self.answer_var.get() == q_data["ans"]:
                self.current_score += 1
            self.question_index += 1
            self.play_question()

        # زر للمضي قدماً للسؤال التالي في المسابقة
        btn_next = ctk.CTkButton(
            self.current_frame,
            text="Next Question",
            font=("Helvetica", 18),
            command=next_q,
            height=50,
            width=200,
        )
        btn_next.pack(pady=40)

    def finish_event(self):
        if self.timer_id:
            self.after_cancel(self.timer_id)
            self.timer_id = None

        final_score = self.current_score
        max_possible = len(self.event_questions)

        # Special logic for Information Technology (20 points)
        if self.active_event_name == "Information Technology":
            final_score = self.current_score * 2
            max_possible = 20

        self.participant_manager.update_score(
            self.current_user, self.active_event_name, final_score, self.is_team
        )
        messagebox.showinfo(
            "Event Over", f"You scored {final_score}/{max_possible} points!"
        )
        self.show_dashboard()
    def try_go_to_menu(self):

        participant = self.participant_manager.get_participant(
            self.current_user, self.is_team
        )

        completed = participant["completed_events"]

        if completed < 5:
            messagebox.showwarning(
            "Finish Events",
            f"You must complete 5 events first! You finished only {completed}/5."
        )
            return
  
        self.show_login_page()

    def show_results_page(self):
        """عرض صفحة المتصدرين وقائمة الشرف"""
        self.clear_frame()
        self.current_frame = ctk.CTkFrame(self)
        self.current_frame.pack(fill="both", expand=True, padx=20, pady=20)

        title_frame = ctk.CTkFrame(self.current_frame, fg_color="transparent")
        title_frame.pack(fill="x", pady=(10, 20))

        # إضافة عنوان جذاب لصفحة المتصدرين
        ctk.CTkLabel(
            title_frame,
            text="🏆 Grand Championship Leaderboard 🏆",
            font=("Helvetica", 36, "bold"),
            text_color="#ffd166",
        ).pack()

        scroll_frame = ctk.CTkScrollableFrame(self.current_frame, width=900, height=500)
        scroll_frame.pack(pady=10, padx=20, fill="both", expand=True)

        inds, teams = self.participant_manager.get_rankings()
        self.translate_current_page()
        def create_rank_row(container, rank, name, score, progress, is_top=False):
            """إنشاء صف واحد في قائمة المتصدرين مع أيقونة المركز"""
            row_color = "#2b2b2b"
            text_color = "white"
            icon = f"#{rank}"

            # تمييز أصحاب المراكز الثلاثة الأولى بألوان خاصة (ذهبية، فضية، برونزية)
            if rank == 1:
                row_color = "#FFD700"  # لون ذهبي للمركز الأول
                text_color = "black"
                icon = "🥇 1st Place"
            elif rank == 2:
                row_color = "#C0C0C0"  # لون فضي للمركز الثاني
                text_color = "black"
                icon = "🥈 2nd Place"
            elif rank == 3:
                row_color = "#CD7F32"  # لون برونزي للمركز الثالث
                text_color = "black"
                icon = "🥉 3rd Place"

            row = ctk.CTkFrame(container, fg_color=row_color, height=50)
            row.pack(fill="x", pady=5, padx=10)
            row.pack_propagate(False)

            ctk.CTkLabel(
                row,
                text=icon,
                font=("Helvetica", 16, "bold"),
                text_color=text_color,
                width=100,
            ).pack(side="left", padx=20)
            ctk.CTkLabel(
                row,
                text=name,
                font=("Helvetica", 18, "bold"),
                text_color=text_color,
                anchor="w",
            ).pack(side="left", padx=20, expand=True, fill="x")
            ctk.CTkLabel(
                row,
                text=f"{score} pts",
                font=("Helvetica", 16, "bold"),
                text_color=text_color,
                width=100,
            ).pack(side="right", padx=20)
            ctk.CTkLabel(
                row,
                text=f"Events: {progress}",
                font=("Helvetica", 12),
                text_color=text_color,
                width=120,
            ).pack(side="right", padx=10)

        # Individuals Section
        ctk.CTkLabel(
            scroll_frame,
            text="👤 Top Individuals",
            font=("Helvetica", 24, "bold"),
            text_color="#3a86ff",
        ).pack(pady=(20, 10))
        if not inds:
            ctk.CTkLabel(
                scroll_frame,
                text="No individuals have started any events yet.",
                font=("Helvetica", 14, "italic"),
            ).pack()
        else:
            for i, p in enumerate(inds[:20]):  # Limit to top 20
                create_rank_row(
                    scroll_frame,
                    i + 1,
                    p["name"],
                    p["total_score"],
                    p["completed_events"],
                )

        # Teams Section
        ctk.CTkLabel(
            scroll_frame,
            text="👥 Top Teams",
            font=("Helvetica", 24, "bold"),
            text_color="#06d6a0",
        ).pack(pady=(40, 10))
        if not teams:
            ctk.CTkLabel(
                scroll_frame,
                text="No teams have started any events yet.",
                font=("Helvetica", 14, "italic"),
            ).pack()
        else:
            for i, p in enumerate(teams[:4]):  # Limit to top 4
                create_rank_row(
                    scroll_frame,
                    i + 1,
                    p["name"],
                    p["total_score"],
                    p["completed_events"],
                )

        btn_back = ctk.CTkButton(
            self.current_frame,
            text="Return to Main Menu",
            font=("Helvetica", 16, "bold"),
            height=45,
            command=self.show_login_page,
            fg_color="#3a86ff",
        )
        btn_back.pack(pady=20)
        self.translate_current_page()


# نقطة الدخول الرئيسية للتطبيق
if __name__ == "__main__":
    app = TournamentApp()
    app.mainloop()  # تشغيل حلقة الأحداث الرئيسية لواجهة المستخدم
