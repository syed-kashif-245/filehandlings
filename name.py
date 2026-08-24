file=open("name.txt","r")
count=0
for i in file:
    print(i.strip(" "))
    count+=1
print(count)