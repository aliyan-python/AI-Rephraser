# AI Rephraser
# Objective: To create a AI Rephraser rephrasing program that replaces common words with synonyms using rule-based logic to improve sentence expression.

import random


def rephrase(sentence):
    sentence = sentence.lower()

    replacements = {
        "very": ["really", "extremely", "super"],
        "happy": ["glad", "joyful", "pleased"],
        "sad": ["unhappy", "down", "low"],
        "good": ["nice", "great", "excellent"],
        "bad": ["poor", "not good", "terrible"],
        "big": ["large", "huge", "giant"],
        "small": ["tiny", "little", "mini"],
        "fast": ["quick", "rapid", "speedy"],
    }

    words = sentence.split()
    new_words = []

    for word in words:
        if word in replacements:
            new_words.append(random.choice(replacements[word]))
        else:
            new_words.append(word)

    return " ".join(new_words)


print("AI Rephrase(Type Exit To Stop)\n")

while True:
    text = input("Enter Sentence:").strip()

    if text == "":
        print("Please Enter A Sentence:")
        continue

    if text.lower() == "exit":
        print("GoodBye")
        break

    output = rephrase(text)
    print("Rephrased:", output)
