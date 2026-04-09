def hangman(word):
    wordLetters=list(word.lower())
    blankWord=[]
    for i in wordLetters:
        blankWord.append("_")
    blankString="".join(blankWord)
    lives=10

    print("-~-~- Hangman: The Sequel -~-~-")
    print("")
    print("The Word is: ")
    print(blankString)

    while blankWord!=wordLetters and lives>0:
        print("")
        userGuess=input("Guess a letter: ").lower()
        if userGuess in wordLetters:
            print("Correct!")
            blankWord[wordLetters.index(userGuess)]=userGuess
        else:
            lives-=1
            print("You have " +str(lives)+" tries left!")
        print("".join(blankWord))    
    
    if blankWord==wordLetters:
        print("")
        print("Congratulations! You guessed the word: " + "".join(blankWord))
    elif lives==0:
        print("")
        print("You ran out of lives! The word was: "+ "".join(wordLetters))
        
hangman("PryZef")