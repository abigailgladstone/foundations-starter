def main():
    sentence = "He went to the store"
    print(sentence)
    len_sen = len(sentence) # includes spaces
    new_sen = sentence[0:len_sen//2]# Does not include space
    print(f"the first half of the sentance is '{new_sen}'")
    end_sen = sentence[len_sen//2:] #Does include space
    print(f"the second half of the sentance is '{end_sen}'")
    add_word = input("give me a word ")
    big_sen = new_sen + " " + add_word + end_sen # You have to add a space before the new word but not after
    print(big_sen)
    
#Learning outcomes on the in-class slides labeled under CS-slides
    
if __name__ == "__main__":
    main()
