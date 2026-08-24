file=open("avarage.txt","r")
arr=file.readlines()
sum=0
for i in arr:
    sum+=int(i)
print(sum/len(arr))