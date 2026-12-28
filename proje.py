import random

words = {
    "谁": "who",
    "奴朋友": "girlfriend",
    "不客气": "your welcome",
    "同学": "classmate",
    "请问": "excues me",
    "高兴": "happy",
    "哪": "which",
    "名字": "name",
    "对不起": "sorry",
    "没关系": "never mind",
    "没事": "it doesn't matter",
    "认识": "know",
    "也": "also",
    "有": "have",
    "多少": "how many",
    "她": "she",
    "工作": "job",
    "喂": "hey",
    "很": "very",
    "姐姐": "elder sister"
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