"""
=========================================
Warisha AI Assistant
Chatbot Engine
Version 1.1
=========================================
"""

import re
import string

from responses import RESPONSES, DEFAULT_RESPONSE


# =====================================================
# Clean User Input
# =====================================================

def preprocess(text):

    text = text.lower().strip()

    removable_punctuation = string.punctuation.replace("+", "").replace("#", "")

    text = text.translate(
        str.maketrans(
            {
                punctuation: " "
                for punctuation in removable_punctuation
            }
        )
    )

    text = re.sub(r"\s+", " ", text).strip()

    return text


# =====================================================
# Find Matching Intent
# =====================================================

def find_response(user_message):

    user_message = preprocess(user_message)

    normalized_responses = {
        preprocess(keyword): response
        for keyword, response in RESPONSES.items()
    }

    # Exact Match
    if user_message in normalized_responses:

        return normalized_responses[user_message]

    # Whole word/phrase match
    padded_message = f" {user_message} "

    for keyword, response in normalized_responses.items():

        if f" {keyword} " in padded_message:

            return response

    return DEFAULT_RESPONSE


# =====================================================
# Main Function
# =====================================================

def get_response(user_message):

    return find_response(user_message)


# =====================================================
# Test Mode
# =====================================================

if __name__ == "__main__":

    print("=" * 50)

    print("Warisha AI Assistant (Console Test)")

    print("=" * 50)

    while True:

        user = input("\nYou : ")

        if user.lower() in [
            "exit",
            "quit",
            "bye"
        ]:

            print("\nBot :", RESPONSES["bye"])

            break

        print(
            "\nBot :",
            get_response(user)
        )
