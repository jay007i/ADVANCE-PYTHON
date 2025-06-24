data = []
for num in range (1 ,10):
    if num%2==0:
        data.append("Even")
print(data)        
print(["Even" for num in range(1,10) if num%2==0])
print(["Even" if num%2==0 else "odd" for num in range(1,10)])