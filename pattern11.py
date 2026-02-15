n = int(input("Enter the number of rows : ")) 

# upper 
for i in range(1,n+1):
   stars = "*"*i
   space = " "*(2*(n-i))
   print(stars,space,stars)

# lower
for i in range(n,0,-1):
   stars = "*"*i
   space = " "*(2*(n-i))
   print(stars,space,stars)   

'''

*      *
**    **
***  ***
********
***  ***
**    **
*      *

'''