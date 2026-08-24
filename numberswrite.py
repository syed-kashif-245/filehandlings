file=open("numberswrite.txt","w")
for i in range (1,11):
    print(i,file=file)
file.close()