
#reverse a vowels letter with sentence;
n="programming"
vowels="AEIOUaeiou"
v=[]
for i in n:
    if i in vowels:
        v=[i]+v
result=""
for i in n:
    if i in vowels:
        result+=v[0]
        v=v[1:]
    else:
        result+=i
print(result)


        
    
        
