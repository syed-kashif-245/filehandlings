file=open("studentinfo.txt","w")
file.write("afroz\n")
file.write("22\n")
file.write("69\n")
file.close()
file=open("studentinfo.txt","r")
for i in file:
    print(i.strip())