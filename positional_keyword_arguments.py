# postional arguments

def display(name,age): 
    print(f"name is {name} and age is {age}")

display("jay",20)    
display(23 ,"jay")  #postional argument is there
# display("jay") #missing 1 required positional argument : 'age' 

# ---------------------------------------------------------------------------------------

# keyword arguments

def display1(name,age):
    print(f"name is {name} and age is {age}")

display1(name = "jay" , age = 20)
display1(age = 20 , name = "jay")

