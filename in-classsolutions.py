def main():
    sentence = "He went to the store"
    print(sentence)
    len_sen = len(sentence)
    new_sen = sentence[0:len_sen//2]
    print(f"the first half of the sentance is '{new_sen}'")
    end_sen = sentence[len_sen//2:]
    print(f"the second half of the sentance is '{end_sen}'")
    add_word = input("give me a word ")
    big_sen = new_sen + " " + add_word + end_sen
    print(big_sen)
    
if __name__ == "__main__":
    main()
