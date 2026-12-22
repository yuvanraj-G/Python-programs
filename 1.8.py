#write python code for continuos three odd numbers: 

n=[8,7,6,5,3,9,8,3,1]
count=0
for i in n:
    if i % 2 == 1:
       count+=1
    else:
        count=0
    if count==3:
        print(True)
        break
else:
    print(False)