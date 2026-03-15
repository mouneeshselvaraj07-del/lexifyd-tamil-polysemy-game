import json
import random


def get_random_word():

    with open("dataset/seed_words.json",encoding="utf-8") as f:

        data = json.load(f)

    return random.choice(data["seed_words"])