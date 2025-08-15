import random 
import os     
# دالة لإنشاء مصفوفة الكلمات
def create_word_matrix():
   
    words = [
        ["house", "mouse", "chair"],
        ["table", "light", "phone"],
        ["water", "earth", "wind"]
    ]
    return words

# دالة لاختيار كلمة عشوائية
def select_random_word(words):
    """تختار كلمة واحدة بشكل عشوائي من المصفوفة المُعطاة."""
    # اختيار صف عشوائي
    random_row = random.choice(words)
    # اختيار كلمة عشوائية من ذلك الصف
    secret_word = random.choice(random_row)
    return secret_word

# دالة جديدة لمسح الشاشة لتحسين الواجهة
def clear_screen():
    """تمسح شاشة الكونسول لتحسين تجربة المستخدم."""
    # 'nt' هو نظام ويندوز، والباقي (ماك، لينكس)
    os.system('cls' if os.name == 'nt' else 'clear')

# دالة اللعبة الرئيسية التي تحتوي على المنطق الكامل
def play_game(secret_word):
    """تحتوي على حلقة اللعبة الرئيسية ومنطق التخمين."""
    guessed_word = "_" * len(secret_word)
    wrong_attempts = 0
    MAX_WRONG_ATTEMPTS = 5
    guessed_letters = [] # قائمة لتخزين الحروف التي تم تخمينها

    print("Welcome to the Word Guessing Game!")
    print(f"I have selected a word. It has {len(secret_word)} letters.")
    input("Press Enter to start...") 

    # حلقة اللعبة تستمر طالما أن المحاولات لم تنتهِ والكلمة لم تكتمل
    while wrong_attempts < MAX_WRONG_ATTEMPTS and guessed_word != secret_word:
        clear_screen() # مسح الشاشة في بداية كل محاولة
        
        print("\n====================================")
        print(f"Word: {' '.join(guessed_word)}") # طباعة الحروف وبينهما مسافة
        print(f"You have {MAX_WRONG_ATTEMPTS - wrong_attempts} wrong attempts left.")
        # طباعة الحروف التي تم تخمينها
        print(f"Guessed letters: {', '.join(sorted(guessed_letters))}")
        print("====================================")
        
        user_input = input("Guess a letter: ").lower() # قراءة الإدخال وتحويله لحرف صغير

        # التحقق من صحة الإدخال
        if not user_input.isalpha() or len(user_input) != 1:
            print("\nInvalid input. Please enter a single letter.")
            input("Press Enter to continue...")
            continue # العودة لبداية الحلقة

        if user_input in guessed_letters:
            print("\nYou have already guessed this letter. Try another one.")
            input("Press Enter to continue...")
            continue

        guessed_letters.append(user_input)

        # البحث عن الحرف في الكلمة السرية
        if user_input in secret_word:
            print(f"\nGood guess! '{user_input}' is in the word.")
            # تحديث الكلمة المخمنة
            new_guessed_word = ""
            for i in range(len(secret_word)):
                if secret_word[i] == user_input:
                    new_guessed_word += user_input
                else:
                    new_guessed_word += guessed_word[i]
            guessed_word = new_guessed_word
        else:
            print(f"\nSorry, '{user_input}' is not in the word.")
            wrong_attempts += 1
        
        if guessed_word != secret_word:
             input("Press Enter to continue...")


    # عرض النتيجة النهائية
    clear_screen()
    print("\n####################################")
    if guessed_word == secret_word:
        print("Congratulations! You guessed the word!")
    else:
        print("Game over! You have used all your attempts.")
    
    print(f"The correct word was: {secret_word}")
    print("####################################")


# هذا الجزء هو المكافئ للدالة الرئيسية main في C++
# يتم تنفيذه فقط عندما يتم تشغيل الملف مباشرة
if __name__ == "__main__":
    # الخطوة 1: إنشاء مصفوفة الكلمات
    word_matrix = create_word_matrix()
    
    # الخطوة 2: اختيار كلمة عشوائية
    secret = select_random_word(word_matrix)
    
    # الخطوة 3: بدء اللعبة
    play_game(secret)

