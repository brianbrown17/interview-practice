def mergeAlternately(word1: str, word2: str) -> str:
    ptr1 = 0
    ptr2 = 0
    word = 1
    merged = []
    while ptr1 < len(word1) or ptr2 < len(word2):
        if word == 1:
            if ptr1 < len(word1):
                merged.append(word1[ptr1])
                ptr1 += 1
            else:
                return ''.join(merged) + word2[ptr2:]
            word = 2
        if word == 2:
            if ptr2 < len(word2):
                merged.append(word2[ptr2])
                ptr2 += 1
            else:
                return ''.join(merged) + word1[ptr1:]
            word = 1
    return ''.join(merged)


if __name__ == '__main__':
    word1 = "ab"
    word2 = "pqrs"
    print(mergeAlternately(word1, word2))