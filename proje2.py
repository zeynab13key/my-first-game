import random

words = {
    "فوق لیسانس روان شناسیم": "I'm master's in psychology",
    "علوم سیاسی": "politics",
    "wich subjects are you taking this term": "چه درس هایی رو این ترم برمیداری",
    "it can not be helped": "کاریش نمیشه کرد",
    "who can stay here until weekend": "چه کسی میتونه تا اخر هفته اینجا بمونه",
    "چه کسی میتونه برام بیاردش": "who can bring it for me",
    "فرار کردن": "run away",
    "I couldn't wait for you": "نمیتونستم منتظر بمونم",
    "چند تا ورزش بلده": "which sports can he play",
    "It's not rocket science": "اپولو ک نمیخوایی هوا کنی",
    "میشه اقدام کنی": "could you take a measure",
    "میشه یه لطفی بهم بکنی": "could you do a favor for me",
    "این کارو برات میکنم": "I'll do that for you",
    "زحمتتون نمیشه": "would you mind",
    "اگه براتون زحمتی نیست": "if it's not truble for you",
    "may I speak to you in orivate": "ممکنه باهات خصوصی صحبت کنم",
    "left overs": "غذای مونده"
    }
    
def start_game():
    word_list = list(words.keys())
    num_questions = min(10, len(word_list))
    selected_words = random.sample(word_list, num_questions)
    score = 0
    print("Welcome to the language-learning game.")

    for a, target_word in enumerate(selected_words):
        correct_answer = words[target_word]
        print(f"\nQuestion {a+1}: What is the meaning of '{target_word}'?")
        user_answer = input("your answer: ")

        if user_answer in correct_answer:
            print("Correct! Well done.")
            score += 1
        else:
            print(f"Wrong! The correct answer was: {correct_answer}")

    print(f"\nYour score: {score} out of 10")


start_game()