
#questions - 9. Vowel Checker: Check whether a character is a vowel or consonant.


vowel = ['a', 'e', 'i', 'o', 'u']

aa = input("Enter a character: ").lower()

if aa in vowel:
    print("yes TRUE")
else:
    print("no FALSE it is consonant")

#--------------------------------

#now we need to add def statements and while loop to check the multiple time at one script run.

def vowel_checker(char):
    vowel = ['a', 'e', 'i', 'o', 'u']
    if char in vowel:
        print("yes TRUE")
    else:
        print("no FALSE it is consonant")       
vowel_checker(aa)