# check anagram strings

str1 = "listen"
str2 = "silent"

if sorted(str1.lower()) == sorted(str2.lower()):
    print("Both strings are anagrams")
else:
    print("Both strings are not anagrams")