str1 = "hello sawadika.\nthis is second day of python practice"
print(str1)

str2 = "how many does it take.\thow many."
print(str2)

#Basic string operations
#concatenation
str1 = "moti"
str2 = "vation"
final_str = str1 + str2
print(final_str)

str3 = "state"
str4 = "ment"
print(str3 + str4)

#length of string
str5 = "python"
str6 = "programming"
len5 = len(str5)
len6 = len(str6)
print(len5)
print(len6)

str6 = "data"
str7 = "science"
print(str6 +" " + str7)
print(len(str6 +" " + str7))

#indexing
str8 = "accounting"
ch = str8[5]
print(ch)

#slicing
#ending ind is not included
str9 = "master_mind"
print(str9[1:6])
print(str9[ : 6])

#negative indexing
str10 = "computer"
print(str10[-1])
print(str10[-3:-1])

#string functions
str11 = "I am a coder"
print(str11.endswith("er"))

str12 = "i am a student" 
print(str12.capitalize()) # capitalizes the first letter of the string
print(str12) # it does not change the original string.

str13 = "it is such a bod habit"
print(str13.replace("o","a")) # replacing old character with new character

print(str13.find("u")) #returns 1st index of 1st character.

print(str13.count("is")) #returns the number of times the substring occurs in the string.
print(str13.count("t"))

# PRACTICE

name = input("Enter your name : ")
len = len(name)
print("length of your name is : " , len)

str = "i have very $ good $ habit"
print(str.count("$"))
