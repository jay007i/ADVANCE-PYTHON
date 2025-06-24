# default arguments on mutable datatypes
def details(name="xyz" ,age = 20):
    print(f"name is {name} and age is {age}")

details("shantanu" , 19)    
print(details.__defaults__)
# --------------------------------------------------------------------
def add(name ,data = None ):
    if data is None:
        data = []
    data.append(name)
    print(data)

add("jay")
add("raj")
add("svayam")
add("ayush")
add('yash')
print(add.__defaults__)#mutable 