file=open("practice2.py","w")
file.write("from datetime import datetime\n"
"date_today=datetime.now()\n"
"print(date_today)")
file1=open("practice2.py","r")
print(file1.read())
file.close()
file=open("practice2.py","r")
content=file.read()


file1.close()
file.close()
file=open("practice2.py","a")
file.write("\n#added a new line")
file.close()
file=open("practice2.py","r")
content=file.read()
print(content)
exec(content)
file1.close()