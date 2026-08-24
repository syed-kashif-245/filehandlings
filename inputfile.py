arr=input("Enter the numbers").split(" ")
file=open("inputfile.txt","w")
for i in arr:
    file.write(i+"\n")
file.close()
file=open("inputfile.txt","r")
for i in file:
    print(i.strip())