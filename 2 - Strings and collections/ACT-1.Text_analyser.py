
print("Welcome to the text analyser!")

para = input("Enter text for analysis: ")
stripped = para.strip()

if stripped == "":
    print("No paragraph entered")

else:
    print(f"Your paragraph:\n{para}")
    print(f"Your paragraph in uppercase:\n{para.upper()}")
    print(f"Your paragraph in lowercase:\n{para.lower()}")
    print(f"Your paragraph without extra spaces:\n{stripped}")
    # end of part 1

    print(f"Total number of characters in the paragraph:\n{len(stripped)}")

    words = stripped.split()
    print(f"Number of words in paragraph:\n{len(words)}")

    print(f"Number of characters excluding spaces:\n{len(stripped.replace(' ', ''))}")
    # end of part 2

    punctuation = ",.!?;:/()\"'-_[]{}\\@#$%^&*+=<>~`|"

    for word in range(len(words)):
        words[word] = words[word].lower()

    for word in range(len(words)):
        clean_word = ""
        for letter in words[word]:
            if letter not in punctuation:
                clean_word += letter
        words[word] = clean_word

    word = 0
    while word < len(words):
        if words[word] == "":
            words.remove(words[word])
        else:
            word += 1
    # end of part 3

    unique = []
    repeated = []

    for word in words:
        if word not in unique:
            unique.append(word)
        elif word not in repeated:
            repeated.append(word)

    once = []
    for word in unique:
        if words.count(word) == 1:
            once.append(word)

    print(f"Number of unique words:\n{len(unique)}")
    print(f"Unique words:\n{sorted(unique)}")
    print(f"Words appearing once:\n{sorted(once)}")
    print(f"Repeated words:\n{sorted(repeated)}")
    # end of part 4

    frequency = {}

    for word in unique:
        frequency[word] = words.count(word)

    for word in sorted(frequency):
        print(f"{word}: {frequency[word]}")
    # end of part 5

    length = len(words[0])

    for word in words:
        if len(word) > length:
            length = len(word)

    shlength = len(words[0])

    for word in words:
        if len(word) < shlength:
            shlength = len(word)

    longest_words = []
    shortest_words = []

    for word in unique:
        if len(word) == length:
            longest_words.append(word)

        if len(word) == shlength:
            shortest_words.append(word)

    print(f"Longest word(s):\n{longest_words}")
    print(f"Length of longest word(s):\n{length}")

    print(f"Shortest word(s):\n{shortest_words}")
    print(f"Length of shortest word(s):\n{shlength}")
    # end of part 6

    empty = True

    while empty == True:
        search = input("Enter a word to search for in your paragraph: ")
        search = search.lower()

        clean = ""

        for letter in search:
            if letter not in punctuation:
                clean += letter

        clean = clean.strip()

        if clean == "":
            empty = True
            print("Please enter a valid word.")
        else:
            empty = False

    if clean in words:
        print(f"{clean} is present in your paragraph")
        print(f"Frequency: {frequency[clean]}")
    else:
        print(f"{clean} is not present in your paragraph")
    # end of part 7
