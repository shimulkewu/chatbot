import json
from difflib import get_close_matches

DATA_FILE = "database/knowledge.json"


def load_data():
    try:
        with open(DATA_FILE, "r") as file:
            return json.load(file)
    except:
        return {}


def save_data(data):
    with open(DATA_FILE, "w") as file:
        json.dump(data, file, indent=4)


def get_answer(question):
    data = load_data()

    questions = list(data.keys())

    # find similar question
    matches = get_close_matches(question.lower(), questions, n=1, cutoff=0.6)

    if matches:
        return data[matches[0]]

    return None


def add_knowledge(question, answer):
    data = load_data()
    data[question.lower()] = answer
    save_data(data)