# using a while loop so that the program keep running untill a conditionis met
while True:
    # program menu
    print("1. Total words")
    print("2. Total characters(with space)")
    print("3. Total characters(without space)")
    print("4. Exit")

    choice = input("select an option: ")
    if choice == "1":
        sentence = input("enter sentence: ")
        # This seperates text by spaces by using .split()
        word = sentence.split()
        # This count the words in a sentence by using len()
        words = len(word)
        print(words)
        print(word)
    elif choice == "2":
        sentence = input("enter sentence: ")
        # Count the words in a sentence
        words = len(sentence)
        print(words)
    elif choice == "3":
        text = input("Enter text: ")
        # This cleans text by removing the spacing in the words
        no_space = text.replace(" ", "")
        counts = len(no_space)
        print(counts)
        print(no_space)

    elif choice == "4":
        print("Goodbye!")
        break
    else:
        print("invalid option")


