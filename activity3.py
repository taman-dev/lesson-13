rowSize = int(input("enter the number of rows: "))
#loop for upper part
for i in range(1, rowSize+1): #loop for rows
  for j in range(1, rowSize-i+1): #loop for columns
   print(end=" ")
   num = 1
  for j in range(2*i-1):
   print(num,end="")
   num = num+1
  print()