def validate_question(text):

    if text is None:
        return False

    required = ["Sentence","Options","Answer"]

    for r in required:
        if r not in text:
            return False

    return True