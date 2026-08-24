file=open("studentscreate.txt","w")
arr=[]
for i in range(0,5):
    arr.append(input(f"enter the {i}th name"))
for i in arr:
    file.write(i+"\n")
file.close()
file=open("studentscreate.txt","r")
for i in file:
    print(i.strip()+" ")
file.close()