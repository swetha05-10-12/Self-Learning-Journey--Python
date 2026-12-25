
print("Welcome to the custom cipher and code-breaker!")

def choice():
    print(" 1. Encrypt a message \n 2. Decrypt a message \n 3. Create a custom cipher \n 4. Analyse a message \n 5. Compare two messages \n 6. Exit")
    ch = int(input("Enter the number of the function you would like to do: "))
    return ch


ch = choice()


def encrypt():
    message = input("Enter message to encrypt: ")
    print(f"Your original message is: {message}")
    shift = int(input("Enter shift: "))

    encrypted = ""

    for character in message:
        if "a" <= character <= "z":
            position = ord(character) - ord("a")
            new_position = (position + shift) % 26
            e = chr(new_position + ord("a"))
            encrypted += e

        elif "A" <= character <= "Z":
            position = ord(character) - ord("A")
            new_position = (position + shift) % 26
            e = chr(new_position + ord("A"))
            encrypted += e

        else:
            encrypted += character

    print(f"Your encrypted message is: {encrypted}")


def decrypt():
    message = input("Enter message to decrypt: ")
    print(f"Your original message is: {message}")
    shift = int(input("Enter shift: "))

    decrypted = ""

    for character in message:
        if "a" <= character <= "z":
            position = ord(character) - ord("a")
            new_position = (position - shift) % 26
            d = chr(new_position + ord("a"))
            decrypted += d

        elif "A" <= character <= "Z":
            position = ord(character) - ord("A")
            new_position = (position - shift) % 26
            d = chr(new_position + ord("A"))
            decrypted += d

        else:
            decrypted += character

    print(f"Your decrypted message is: {decrypted}")


def custom():
    string = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    key = ""

    for character in string:
        while True:
            char = input(f"Enter replacement for {character}: ")

            if len(char) == 1 and char.upper() in string and char.upper() not in key:
                key += char.upper()
                break
            else:
                print("Enter one unused English letter only.")

    print(f"Your custom alphabet is: {key}")

    while True:
        decide = input("Would you like to encrypt or decrypt using your key? (E/D): ")

        if decide.upper() == "E":
            custom_encrypt(key)
            break

        elif decide.upper() == "D":
            custom_decrypt(key)
            break

        else:
            print("Please choose E or D.")


def custom_encrypt(key):
    string = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"

    message = input("Enter a message to encrypt: ")
    message = message.upper()
    encrypted = ""

    for character in message:
        if character in string:
            index = string.index(character)
            encrypted += key[index]
        else:
            encrypted += character

    print(f"Your encrypted message is: {encrypted}")


def custom_decrypt(key):
    string = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"

    message = input("Enter a message to decrypt: ")
    message = message.upper()
    decrypted = ""

    for character in message:
        if character in key:
            index = key.index(character)
            decrypted += string[index]
        else:
            decrypted += character

    print(f"Your decrypted message is: {decrypted}")


def analyse():
    text = input("Enter text for analysis: ")

    char_count = len(text)
    letter_count = 0
    upper = 0
    lower = 0
    digits = 0
    spaces = 0
    symbols_count = 0
    vowels = 0
    consonants = 0

    num = "1234567890"
    symbols = "!@#$%^&*()-_=+[]{}\\|;:'\",<.>/?`~"
    alphabet = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    vowel_list = "AEIOU"

    for character in text:

        if character in num:
            digits += 1

        elif character == " ":
            spaces += 1

        elif character in symbols:
            symbols_count += 1

        elif character.upper() in alphabet:
            letter_count += 1

            if character.isupper():
                upper += 1
            else:
                lower += 1

            if character.upper() in vowel_list:
                vowels += 1
            else:
                consonants += 1

        else:
            symbols_count += 1

    print("\n--- MESSAGE ANALYSIS ---")
    print(f"Total characters: {char_count}")
    print(f"Letters: {letter_count}")
    print(f"Uppercase letters: {upper}")
    print(f"Lowercase letters: {lower}")
    print(f"Digits: {digits}")
    print(f"Spaces: {spaces}")
    print(f"Symbols/other characters: {symbols_count}")
    print(f"Vowels: {vowels}")
    print(f"Consonants: {consonants}")


def compare():
    m1 = input("Enter first message for comparison: ")
    m2 = input("Enter second message for comparison: ")


    l1 = len(m1)
    l2 = len(m2)

    if l1 > l2:
        print(f"Message 1 has {l1-l2} characters more than Message 2")
    elif l2 > l1:
        print(f"Message 2 has {l2-l1} characters more than Message 1")
    else:
        print("Message 1 and Message 2 have the same number of characters")

    w1 = len(m1.split())
    w2 = len(m2.split())

    if w1 > w2:
        print(f"Message 1 has {w1-w2} words more than Message 2")
    elif w2 > w1:
        print(f"Message 2 has {w2-w1} words more than Message 1")
    else:
        print("Message 1 and Message 2 have the same number of words")

    matching_ch = ""
    matching_pos = 0

    for i in range(min(len(m1), len(m2))):
        if m1[i] == m2[i]:
            matching_ch += m1[i]
            matching_pos += 1

    print(f"Matching characters: {matching_ch}")
    print(f"Matching positions: {matching_pos}")

    if min(len(m1), len(m2)) > 0:
        similarity = (matching_pos / min(len(m1), len(m2))) * 100
    else:
        similarity = 0

    print(f"Position similarity: {similarity:.2f}%")

    common = []

    for character in m1:
        if character in m2 and character not in common:
            common.append(character)

    print(f"Common characters: {common}")
    print(f"Total common characters: {len(common)}")

   
    words1 = m1.split()
    words2 = m2.split()

    m1_words = []
    m2_words = []

    for word in words1:
        if word not in words2 and word not in m1_words:
            m1_words.append(word)

    for word in words2:
        if word not in words1 and word not in m2_words:
            m2_words.append(word)

    print(f"Only in Message 1: {m1_words}")
    print(f"Only in Message 2: {m2_words}")

   
    unique_words = set(words1 + words2)
    common_words = set(words1) & set(words2)

    if len(unique_words) > 0:
        word_similarity = (len(common_words) / len(unique_words)) * 100
    else:
        word_similarity = 0

    print(f"Common words: {common_words}")
    print(f"Total unique words: {len(unique_words)}")
    print(f"Overall word similarity: {word_similarity:.2f}%")



if ch == 1:
    encrypt()

elif ch == 2:
    decrypt()

elif ch == 3:
    custom()

elif ch == 4:
    analyse()

elif ch == 5:
    compare()

elif ch == 6:
    print("Goodbye!")

else:
    print("Invalid option.")
