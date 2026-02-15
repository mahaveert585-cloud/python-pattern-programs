
n = int(input("Enter the number of rows : ")) 

for i in range(1,n+1):
    for j in range(1,i+1):
        print(j,end=" ")
    print()    

print("\n\n")
'''
1
12
123
1234
12345

'''

 
 




for i in range(n,0,-1):
    for j in range(1,i+1):
        print(j,end=" ")
    print()    

print("\n\n")
'''
12345
1234
123
12
1

'''



num = 1
for i in range(1,n+1):
    for j in range(i):
        print(num, end=" ")
        num+=1
    print()    

print("\n\n")
'''
1
2 3
4 5 6
7 8 9 10

'''

 

for i in range(1,n+1):
    for j in range(i):
        print(i,end=" ")
    print()    

'''
 
1
22
333
4444
55555

 '''   