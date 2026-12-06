# merge string alternatively


# from itertools import zip_longest

# def mergeAlternately(word1: str, word2: str) -> str:
    # return "".join(a + b for a, b in zip_longest(word1, word2, fillvalue=""))

def mergeAlternately( word1: str, word2: str) -> str:
    i=0
    j=0
    result=[]
    while i<len(word1) and j<len(word2):
        result.append(word1[i])
        i+=1
        result.append(word2[j])
        j+=1
    result.append(word1[i:])
    result.append(word2[j:])
    return "".join(result)
word1='abc'
word2='pqr'
print(mergeAlternately(word1,word2))
