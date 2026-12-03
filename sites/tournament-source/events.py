# فئة إدارة الفعاليات (الأحداث) البرمجية
# هذه الفئة مسؤولة عن تخزين وتنظيم كافة الأسئلة والتعليمات والبيانات المتعلقة بالمسابقات
class EventManager:
    def __init__(self):
        # القاموس الرئيسي الذي يحتوي على تفاصيل كافة الفعاليات المتاحة في البطولة
        self.events = {
            "Color Mixing Challenge": {
                "type": "Individuals",  # مخصص للمشاركين الأفراد فقط
                "instructions": "Identify the result of mixing two colors. Select the correct mixed color from the options provided.",
                "questions": [
                    {
                        "q": "Red + Blue = ?",
                        "opts": ["Purple", "Green", "Orange", "Yellow"],
                        "ans": "Purple",
                    },
                    {
                        "q": "Yellow + Blue = ?",
                        "opts": ["Green", "Purple", "Orange", "Brown"],
                        "ans": "Green",
                    },
                    {
                        "q": "Red + Yellow = ?",
                        "opts": ["Orange", "Green", "Purple", "Pink"],
                        "ans": "Orange",
                    },
                    {
                        "q": "Red + White = ?",
                        "opts": ["Pink", "Grey", "Light Red", "Magenta"],
                        "ans": "Pink",
                    },
                    {
                        "q": "Black + White = ?",
                        "opts": ["Grey", "Navy", "Silver", "Brown"],
                        "ans": "Grey",
                    },
                    {
                        "q": "Red + Green = ?",
                        "opts": ["Brown", "Yellow", "Purple", "Black"],
                        "ans": "Brown",
                    },
                    {
                        "q": "Blue + Green = ?",
                        "opts": ["Cyan", "Magenta", "Yellow", "Black"],
                        "ans": "Cyan",
                    },
                    {
                        "q": "Orange + Blue = ?",
                        "opts": ["Brown", "Green", "Purple", "Black"],
                        "ans": "Brown",
                    },
                    {
                        "q": "Yellow + Red = ?",
                        "opts": ["Orange", "Pink", "Peach", "Brown"],
                        "ans": "Orange",
                    },
                    {
                        "q": "White + Blue = ?",
                        "opts": ["Light Blue", "Cyan", "Navy", "Grey"],
                        "ans": "Light Blue",
                    },
                ],
            },
            "Letter Match Challenge": {
                "type": "Individuals",
                "instructions": "Test your logic with letters! Complete the sequences or unscramble the words.",
                "questions": [
                    {
                        "q": "Which letter comes next? A, C, E, G, ?",
                        "opts": ["I", "H", "J", "K"],
                        "ans": "I",
                    },
                    {
                        "q": "Rearrange 'YTPHON' to form a programming language:",
                        "opts": ["PYTHON", "TYPHON", "PHONYT", "NTPHOY"],
                        "ans": "PYTHON",
                    },
                    {
                        "q": "Which letter does not belong? A, E, I, O, U, Z",
                        "opts": ["Z", "A", "U", "I"],
                        "ans": "Z",
                    },
                    {
                        "q": "What is the 5th letter of the alphabet?",
                        "opts": ["E", "D", "F", "G"],
                        "ans": "E",
                    },
                    {
                        "q": "Reverse the letters: 'APPLE'",
                        "opts": ["ELPPA", "ALPEP", "LEPPA", "EPPLA"],
                        "ans": "ELPPA",
                    },
                    {
                        "q": "Which set consists of only vowels?",
                        "opts": ["A, E, I", "B, C, D", "X, Y, Z", "Q, W, E"],
                        "ans": "A, E, I",
                    },
                    {
                        "q": "Find the missing letter: B, ?, D, E",
                        "opts": ["C", "F", "A", "G"],
                        "ans": "C",
                    },
                    {
                        "q": "Which letter comes before M?",
                        "opts": ["L", "N", "K", "O"],
                        "ans": "L",
                    },
                    {
                        "q": "Rearrange 'DOG' to form 'GOD'",
                        "opts": ["GOD", "ODG", "GDO", "DGO"],
                        "ans": "GOD",
                    },
                    {
                        "q": "How many letters in 'ALPHABET'?",
                        "opts": ["8", "7", "9", "6"],
                        "ans": "8",
                    },
                ],
            },
            "Math Quiz": {
                "type": "Both",  # متاح للأفراد والفرق على حد سواء
                "instructions": "Mental math challenge! Solve the math problems as fast as you can.",
                "questions": [
                    {"q": "5 + 7 = ?", "opts": ["12", "11", "13", "10"], "ans": "12"},
                    {"q": "15 - 8 = ?", "opts": ["7", "6", "8", "9"], "ans": "7"},
                    {"q": "3 * 6 = ?", "opts": ["18", "15", "16", "21"], "ans": "18"},
                    {"q": "20 / 4 = ?", "opts": ["5", "6", "4", "2"], "ans": "5"},
                    {"q": "9 + 9 = ?", "opts": ["18", "16", "17", "19"], "ans": "18"},
                    {"q": "12 * 2 = ?", "opts": ["24", "22", "26", "20"], "ans": "24"},
                    {"q": "50 / 2 = ?", "opts": ["25", "30", "20", "15"], "ans": "25"},
                    {
                        "q": "100 - 45 = ?",
                        "opts": ["55", "65", "45", "50"],
                        "ans": "55",
                    },
                    {"q": "7 * 7 = ?", "opts": ["49", "42", "56", "35"], "ans": "49"},
                    {"q": "81 / 9 = ?", "opts": ["9", "8", "7", "10"], "ans": "9"},
                ],
            },
            "Who Am I - Animals": {
                "type": "Both",
                "instructions": "Identify the animal based on the clues provided. Fun and easy!",
                "questions": [
                    {
                        "q": "I have a long neck and spots. I am the tallest animal. Who am I?",
                        "opts": ["Giraffe", "Elephant", "Zebra", "Lion"],
                        "ans": "Giraffe",
                    },
                    {
                        "q": "I am the king of the jungle and have a large mane. Who am I?",
                        "opts": ["Lion", "Tiger", "Leopard", "Cheetah"],
                        "ans": "Lion",
                    },
                    {
                        "q": "I am a large ocean mammal that breathes through a blowhole. Who am I?",
                        "opts": ["Whale", "Dolphin", "Shark", "Seal"],
                        "ans": "Whale",
                    },
                    {
                        "q": "I can hop and have a pouch to carry my baby. Who am I?",
                        "opts": ["Kangaroo", "Wallaby", "Koala", "Opossum"],
                        "ans": "Kangaroo",
                    },
                    {
                        "q": "I have black and white stripes and look like a horse. Who am I?",
                        "opts": ["Zebra", "Horse", "Donkey", "Pony"],
                        "ans": "Zebra",
                    },
                    {
                        "q": "I am slow and carry my house on my back. Who am I?",
                        "opts": ["Turtle", "Snail", "Sloth", "Crab"],
                        "ans": "Turtle",
                    },
                    {
                        "q": "I have a long trunk and large ears. Who am I?",
                        "opts": ["Elephant", "Rhino", "Hippo", "Tapir"],
                        "ans": "Elephant",
                    },
                    {
                        "q": "I can fly and hunt at night with my large eyes. Who am I?",
                        "opts": ["Owl", "Eagle", "Hawk", "Bat"],
                        "ans": "Owl",
                    },
                    {
                        "q": "I am known for being man's best friend. Who am I?",
                        "opts": ["Dog", "Cat", "Rabbit", "Hamster"],
                        "ans": "Dog",
                    },
                    {
                        "q": "I can change my color to match my surroundings. Who am I?",
                        "opts": ["Chameleon", "Frog", "Lizard", "Snake"],
                        "ans": "Chameleon",
                    },
                ],
            },
            "Memory/Matching Game": {
                "type": "Both",
                "instructions": "Memory Challenge! Find all matching pairs within 30 seconds. Be fast!",
                "letters": ["A", "B", "C", "D", "E", "F"],  # إجمالي 12 بطاقة (6 أزواج)
            },
            "Word Scramble": {
                "type": "Both",
                "instructions": "Unscramble the letters to find the correct English word. Speed is key!",
                "questions": [
                    {
                        "q": "Unscramble: O M P U C T E R",
                        "opts": ["COMPUTER", "COMPUTRE", "COMPTERU", "COMPURTE"],
                        "ans": "COMPUTER",
                    },
                    {
                        "q": "Unscramble: L P P E A",
                        "opts": ["APPLE", "ALPEP", "PAPLE", "EPPLA"],
                        "ans": "APPLE",
                    },
                    {
                        "q": "Unscramble: T N R E E I N T",
                        "opts": ["INTERNET", "ENTERINT", "TENNITER", "RENTENIT"],
                        "ans": "INTERNET",
                    },
                    {
                        "q": "Unscramble: K O O B",
                        "opts": ["BOOK", "KOOB", "OKBO", "OOKB"],
                        "ans": "BOOK",
                    },
                    {
                        "q": "Unscramble: S C H O L O",
                        "opts": ["SCHOOL", "SCHOLO", "CHOSOL", "LOOCHS"],
                        "ans": "SCHOOL",
                    },
                    {
                        "q": "Unscramble: W I N O D W",
                        "opts": ["WINDOW", "WINDWO", "WINODW", "WONDWI"],
                        "ans": "WINDOW",
                    },
                    {
                        "q": "Unscramble: B O T E T L",
                        "opts": ["BOTTLE", "BOTTEL", "BOTLET", "TOBBLE"],
                        "ans": "BOTTLE",
                    },
                    {
                        "q": "Unscramble: P O H N E",
                        "opts": ["PHONE", "PHENO", "PONHE", "ENOHP"],
                        "ans": "PHONE",
                    },
                    {
                        "q": "Unscramble: M U O S E",
                        "opts": ["MOUSE", "MOUES", "SUOME", "ESUOM"],
                        "ans": "MOUSE",
                    },
                    {
                        "q": "Unscramble: K E Y O B A R D",
                        "opts": ["KEYBOARD", "KEYBROAD", "KABOERDY", "BORYKEDA"],
                        "ans": "KEYBOARD",
                    },
                ],
            },
            "Information Technology": {
                "type": "Both",
                "instructions": "Test your tech knowledge! This event is worth 20 points (2 points per correct answer).",
                "questions": [
                    {
                        "q": "What does CPU stand for?",
                        "opts": [
                            "Central Processing Unit",
                            "Computer Personal Unit",
                            "Central Peripheral Unit",
                            "Control Process Unit",
                        ],
                        "ans": "Central Processing Unit",
                    },
                    {
                        "q": "Which of these is an operating system?",
                        "opts": ["Windows", "Google", "Facebook", "Amazon"],
                        "ans": "Windows",
                    },
                    {
                        "q": "What is the main language used for web styling?",
                        "opts": ["CSS", "HTML", "Python", "Java"],
                        "ans": "CSS",
                    },
                    {
                        "q": "Who is the co-founder of Microsoft?",
                        "opts": [
                            "Bill Gates",
                            "Steve Jobs",
                            "Elon Musk",
                            "Mark Zuckerberg",
                        ],
                        "ans": "Bill Gates",
                    },
                    {
                        "q": "What does RAM stand for?",
                        "opts": [
                            "Random Access Memory",
                            "Read Access Memory",
                            "Rapid Access Module",
                            "Remote Access Memory",
                        ],
                        "ans": "Random Access Memory",
                    },
                    {
                        "q": "What is a common name for a software error?",
                        "opts": ["Bug", "Worm", "Ant", "Fly"],
                        "ans": "Bug",
                    },
                    {
                        "q": "Which company developed the iPhone?",
                        "opts": ["Apple", "Samsung", "Nokia", "Sony"],
                        "ans": "Apple",
                    },
                    {
                        "q": "What does WWW stand for?",
                        "opts": [
                            "World Wide Web",
                            "World Wild West",
                            "Web Wide World",
                            "World Web Wide",
                        ],
                        "ans": "World Wide Web",
                    },
                    {
                        "q": "Which of these is a programming language?",
                        "opts": ["Python", "HTML", "Chrome", "Excel"],
                        "ans": "Python",
                    },
                    {
                        "q": "What is the name of the 'brain' of the computer?",
                        "opts": ["CPU", "RAM", "GPU", "Hard Drive"],
                        "ans": "CPU",
                    },
                ],
            },
        }

    def get_event_names(self, is_team=False):
        """استرجاع قائمة أسماء الفعاليات المتاحة بناءً على نوع المشاركة (فردي أو فريق)"""
        available = []
        for name, data in self.events.items():
            # إذا كان المشارك فريقاً، يتم تخطي الفعاليات المخصصة للأفراد فقط
            if is_team and data["type"] == "Individuals":
                continue
            available.append(name)
        return available

    def get_questions(self, event_name):
        """الحصول على مجموعة الأسئلة الخاصة بفعالية معينة"""
        if event_name in self.events and "questions" in self.events[event_name]:
            return self.events[event_name]["questions"]
        return []

    def get_instructions(self, event_name):
        """الحصول على نص التعليمات الخاص بفعالية معينة"""
        if event_name in self.events:
            return self.events[event_name]["instructions"]
        return "No instructions available for this event."

    def get_matching_letters(self):
        """استرجاع قائمة الأحرف المستخدمة في لعبة الذاكرة وتطابق البطاقات"""
        return self.events["Memory/Matching Game"]["letters"]
