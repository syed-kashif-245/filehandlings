file=open("numbers.txt","w")
file.write("1\n2\n3\n4\n5\n6")
file.close()
file=open("numbers.txt","r")
sum=0
for i in file.readlines():
    sum+=int(i)
print(sum)