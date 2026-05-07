import random
import string


def generate_random_text(length=6):

    characters = string.ascii_letters

    random_text = ''.join(
        random.choice(characters)
        for _ in range(length)
    )

    return random_text


def generate_note_title():

    random_value = generate_random_text()

    return f"Note_{random_value}"


def generate_note_description():

    random_value = generate_random_text(10)

    return f"Description_{random_value}"