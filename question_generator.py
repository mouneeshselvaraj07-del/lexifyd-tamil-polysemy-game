from llm_module import generate_text


def generate_question(word):

    prompt = f"""
Tamil word: {word}

Create a Tamil language challenge question to test the meaning of the word in context.

Rules:
- Write one sentence with a blank.
- Provide 4 answer options.
- Only one option should be correct.
- The other 3 must be meaningful but incorrect distractors.

Format exactly like this:

Sentence: <sentence with blank>

Options:
A) ...
B) ...
C) ...
D) ...

Answer: <correct option>
"""

    result = generate_text(prompt)

    return result