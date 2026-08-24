file=open("names.txt","r")
for i in file:
    if(len(i)>6):
        print(i)