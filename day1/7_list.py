# list -ordered ,duplicate,store multiple data type and values
a=[1,2,3,4,5]
print(a)
b=[1,"hello",3.14,True]
print(b)
#accessing list element
print(a[0]) #1
print(a[4]) #5
print(a[-1]) #5
print(a[-5]) #1

#tuple
t=(1,2,3,4,5)
print(t)
#set
s={1,2,3,4,5}
print(s)
#dictionary
d={"name":"john","age":30,"city":"new york"}
print(d)

#print the above data all in one
data=[a,t,s,d]
print(data)
