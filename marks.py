file=open("marks.txt","r")
for i in file:
    arr=i.split(" ")
    if(int(arr[1])>50):
        print(arr[0])