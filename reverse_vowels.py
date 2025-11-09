def reverseVowels(s) -> str:
    ptr1 = 0
    ptr2 = len(s) - 1
    vowels = ["a", "A", "e", "E", "i", "I", "o", "O", "u", "U"]

    new_string = ["" for i in s]
    # or list(s)
    print(new_string)

    while ptr1 < ptr2:
        ptr1_vowel = s[ptr1] in vowels
        ptr2_vowel = s[ptr2] in vowels

        if ptr1_vowel and ptr2_vowel:
            new_string[ptr1] = s[ptr2]
            new_string[ptr2] = s[ptr1]
            ptr1 += 1
            ptr2 -= 1
            continue

        if not ptr1_vowel:
            new_string[ptr1] = s[ptr1]
            ptr1 += 1
        
        if not ptr2_vowel:
            new_string[ptr2] = s[ptr2]
            ptr2 -= 1

    return ''.join(new_string)
    

if __name__ == "__main__":
    word = "leetcode"
    print(reverseVowels(word))