# if cod1:
#     code1
# elif code2:
#     code2
# elif code3:
#     code3
# else:
#     code4

# code1 if cond1 else code2 if cond2 else code3 if cond3 else code4                    

num = int(input("Enter a Number:"))
if num > 0:
    print("positive")
elif num < 0:
    print("negative")
else :
    print("Zero")


print("positive" if num > 0 else "negative" if num < 0 else "zero")