# variable length positional arguments

def addition(*nums):
    sum1 = 0
    print(nums)
    for n in nums:
        sum1 = sum1 + n
    return sum1

print(addition(10 ,20 ,30))    
print(addition(10 ,40 , 50 ,60)) #return taple types
print("------------------------------")
# ------------------------------------------------------------
def add(**nums1):
    return sum(nums1.values())#return dict values
print(add (n1 = 10,n2 = 20 , n3 = 40, n4 = 69 ))   
print(add (n1 = 15,n2 = 223 , n3 = 443, n4 = 6942 ))
print("-------------------------------------------------------------")
# ------------------------------------------------------------------
# mixing variable length keyword and positional arguments

def add1(*num3 ,**num2):
    return sum(num2.values())
print(add1(100,200,300,n1= 10 , n2 =201 , n3 = 403))    
