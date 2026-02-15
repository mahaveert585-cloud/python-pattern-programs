# hallon triangle

n = int(input("Enter rows: "))

# Upper part
for i in range(1, n + 1):
    if i == 1:
        print(" " * (n - i) + "*")
    else:
        print(" " * (n - i) + "*" + " " * (2*i - 3) + "*")

# Lower part
for i in range(n - 1, 0, -1):
    if i == 1:
        print(" " * (n - i) + "*")
    else:
        print(" " * (n - i) + "*" + " " * (2*i - 3) + "*")



'''

   *
  * *
 *   *
*     *
 *   *
  * *
   *

'''