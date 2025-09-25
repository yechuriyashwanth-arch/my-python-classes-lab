f=open("data.txt","r")#open in read mode
f.close()

# example
f=open ("data.txt","w")
f.write("Hello,python!\n")
f.close()
#write lines

f=open("data.txt","w")
f.write (["Line1\n","Line2\n","Line3\n"])
f.close()
#read

f=open("data.txt","r")
print(f.read())#reads entire file
print(f.read(5))#reads first 5 charaters
f.close()
#read line

f=open("data.txt","r")
print(f.readline())#first line
print(f.readline())#second line
#read lines

f=open("data.txt","r")
lines =f.readlines()
print(lines)#["Line1\n","Line2\n","Line3\n"]
f.close()
#random access file

f=open("data.txt","r")
print(f.read(5))#read first 5 characters
print("pointer at :",f.tell())#show position
f.seek(0)
print(f.read(5))
f.close()

