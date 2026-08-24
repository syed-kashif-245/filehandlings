file=open("writestudent.txt","w")
file.write("kashif\n")
file.write("aman\n")
file.write("taj")
file.close()
file=open("writestudent.txt","r")
for i in file:
    print(i)