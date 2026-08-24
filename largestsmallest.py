file=open("even.txt","r")
min1=198476
max1=0
for i in file:
   max1= max(max1,int(i))
   min1=min(min1,int(i))
print(max1)
print(min1)