text1 = input("Enter the first text: ")
text2 = input("Enter the second text: ")


if len(text1) != len(text2):
    print("The two texts don't have the same length")
else:
    freq = {}
    for char in text1:
        freq[char] = freq.get(char, 0) + 1
    for char in text2:
        freq[char] = freq.get(char, 0) - 1
    if all(v == 0 for v in freq.values()):
        print("Its a anagram: ")
    else:
        print("It is not an anagram: ")

    if sorted(text1) == sorted(text2):
        print("Its a Anagram")
    else:
        print("Not a Anagram")








