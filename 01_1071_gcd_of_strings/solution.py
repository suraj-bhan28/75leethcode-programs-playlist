#greatest common divisor in string 


def gcdOfStrings(str1: str, str2: str) -> str:
        l1=len(str1)
        l2=len(str2)
        for i in range(min(l1,l2),0,-1):
            if(l1%i==0 and l2%i==0):
                t1=l1//i
                t2=l2//i
                if (str1[:i]*t1==str1 and str1[:i]*t2==str2):
                    return str1[:i]
        return ""
str1='ABABAB'
str2='ABAB'
print(gcdOfStrings(str1,str2))


#using gcd
# import math

# def gcdOfStrings(str1: str, str2: str) -> str:
#     l1, l2 = len(str1), len(str2)
#     g = math.gcd(l1, l2)
    
#     # Verify str1 and str2 are purely repetitions of str1[:g]
#     if (all(str1[j] == str1[j % g] for j in range(l1)) and
#         all(str2[j] == str1[j % g] for j in range(l2))):
#         return str1[:g]
        
#     return ""
