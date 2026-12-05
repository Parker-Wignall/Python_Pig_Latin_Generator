"""A program that takes any word as an input and returns its Pig Latin equivalent
Pig Latin - Take an English word that begins with a consonant, move consonant to the end, then, add ay to the end of the word
(unless it begins with a vowel, then end it with way)

"""


def main():
    """
    Takes an input and prints it to terminal in pig latin
    """

    word = input(
        "Enter a word that begins with a consonant that you'd like to make into Pig Latin")

    # grab the letter first in the word
    print(f"Original word is : {word}")

    word_list = list(word)

    print(f"Word broken down is : {word_list}")

    consonant = word_list.pop(0)

    print(f"consonant is : {consonant}")

    word_list.append(consonant)

    print(f"added consonant to the end of the string : {word_list}")

    if consonant in ['a', 'e', 'i', 'o', 'u']:
        word_list.append("way")
    else:
        word_list.append("ay")

    return_string = ""

    for letter in word_list:
        return_string += letter

    print(return_string)


main()
