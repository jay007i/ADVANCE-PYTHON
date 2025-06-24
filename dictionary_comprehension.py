nums = [1 ,2 ,3 ,4 ,5 ,6]
# my_dict = {}
# for num in nums:
#     my_dict[num]=num**2

# print(my_dict)    

print({jay:jay**2 for jay in nums if jay%2==0 })
print("----------------------------------------------------------")

str1 = "cOdinG "
dict = {}
for char in str1:
    dict[char.upper()] = (ord(char),ord(char.swapcase()))
print(dict)    


print({char.upper():(ord(char),ord(char.swapcase())) for char in str1})