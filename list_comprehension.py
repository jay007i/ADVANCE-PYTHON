nums = [90,0,-302 , 33 ,-21, 320]
status=[]
# for num in nums:
#     if num > 0:
#         status.append("positive")
#     elif num < 0:
#         status.append("negative")
#     else:
#         status.append("Zero")        

# print(status)        

print(["positive" if num>0 else "negative" if num < 0 else "zero" for num in nums])