#Sort Dictionary by key or value
#Write a function to sort  Dictionary by keys or values in ascending or descending order
#LOGIC: Use the sorted()function with a custom key or use list comprehension
#INPUT:{"C":3,"B":2,"A":1}
#OUTPUT:{"A":1,"B":2,"C":3}
d={"C":3,"B":2,"A":1}
ascending=dict(sorted(d.items()))
descending=dict(sorted(d.items(),reverse=True))
print("Ascending order:",ascending)
print("Descending order:",descending)




#Remove all Elements from a dictionary
#Logic:use clear method or assign an empty dictionary
#INPUT:{"C":3,"B":2,"A":1}
#output:{}
dict={"C":3,"B":2,"A":1}
dict={}
print(dict)

#Count the number of Non-Empty values in a Dictionary
#Write a function to count the number of non-empty values in a dictionary
#LOGIC:Iterate through the dictionary and count values that are not empyu
#INPUT:{"A":1,"B":"","C":3,"D":None,"E":Five}
#OUTPUT:Number of non empty values =3
dict={"A":1,"B":"","C":3,"D":None,"E":"Five"}
count=0
for i in dict.values():
    if dict[i]!=" "or  dict[i]!=None:
        count+=1
    else:
        pass    

print("Number of non empty values:",count)

#Queue implementation with size limit
import sys

class Queue:
    def __init__(self,queuesize):
        self.queueList =[]                 #queue created
        self.queueSize =  queuesize 

    def isFull(self):
        if len(self.queueList) == self.queueSize :
            return True
        else:
            return False                  
    
    
    def Enqueue(self, val):  #Add element in queue from rear
        if self.isFull():
            print("Queue is full ")    
        else:
            self.queueList.append(val)



    def displayQueue(self):
        print("============================")
        print(self.queueList)
        print("============================")
            
    def isEmpty(self):
        if self.queueList == []:
            return True
        else:
            return False
        
    def dequeue(self):
        if self.isEmpty():
            print("Queue is empty..")

        else:
            return self.queueList.pop(0)    
        

    def deleteQueue(self):
        self.queueList = None
        return "Queue is deleted"
    
    def peekElement(self):#returns first element of queue
        if self.isEmpty():
            print("Queue is empty. ")
        else:
            return self.queueList[0]#slicing of list

size = int(input("enter the size of the queue : ")) 
queueObj = Queue(size)    #Queue object has created      




while True:
    
    print("1.Enqueue element in Queue: ")
    print("2. Display Queue elements: ")
    print("3. Check IS empty? ")
    print("4. Dequeue the element")
    print("5. Delete the queue ")
    print("6. Peek Element ")
    print("7. Exit. ")


    choice = int(input("enter your choice: "))
    if choice == 1:
        val = int(input("enter the value for stack: "))
        queueObj.Enqueue(val)


    elif choice == 2:
        queueObj.displayQueue()

    elif choice == 3:
        print(queueObj.isEmpty())

    elif choice == 4:
        print(queueObj.dequeue())

    elif choice == 5:
        print(queueObj.deleteQueue())  

    elif choice == 6:
        print(queueObj.peekElement())      

    elif choice == 7:
        sys.exit()


#find the gratest element    #Time complexity=O(n)
def findGreat(array):
    firstValue=array[0] #firstValue=2
    for i in range(1,len(array)):#====>O(N)
        if array[i]>firstValue: #====>O(1)
            firstValue=array[i] #====>O(1)
    return firstValue   #====>O(1)


array=[2,3,4,5,6,7,9,8]
print(findGreat(array))


#Removal of special characters
def specialSym(s):
    count = 0
    for i in s:
        if not i.isalnum():   
            count += 1
    return count

str = "gaggg54@#vscsd!s"
print(specialSym(str))




#Find the sqares from the list
Find perfect square elements without using math library
def area(lst):
    square_elements = []
    for i in lst:
        if i >= 0:
            for j in range(i + 1):
                if j * j == i:
                    square_elements.append(i)
                    break
    return square_elements

n = int(input("Enter size of the list: "))
lst = []

for i in range(n):
    num = int(input("Enter element: "))
    lst.append(num)

print("Original list:", lst)

result = area(lst)
print("Perfect square elements:", result)  




#Linear Search     #O(n)
def linearSearch(array,target):
    for i in range(len(array)):#=============>O(n)
        if array[i]==target:#================>O(1)
            return i#========================>O(1)
    return -1 #==============================>O(1)


array=[1,2,3,4,5,6,7,8,9,10]
target=9
result=linearSearch(array,target)
if result==-1:
    print("Element not found")
else:
    print("Element fount at index=",result)    




#Binary Search
#Binary  search is faster that linear search
#Works only for sorted array
def binarySearch(array,target):
    # mid=len(array)//2
    start=0
    end=len(array)-1
    while start<=end:
        mid=(start+end)//2
        if array[mid]==target:
            return mid
        elif array[mid]<target:
            start=mid+1
        else:
            end=mid-1    
    return -1

sorted_array=[1,2,3,4,5,6,7,8,9,10]
target=9
result=binarySearch(sorted_array,target)
if result==-1:
    print("Element not found")
else:
    print("Element fount at index=",result)    





#LinkedList

class Node:
    def __init__(self,data):
        self.data=data
        self.next=None

class LinkedList:
    def __init__(self):
        self.head=None

linkedlist=LinkedList()
linkedlist.head=Node(5)  #first node
second         =Node(10)
third          =Node(45)
fourth         =Node(20)

#Linking part
linkedlist.head.next=second
second.next=third
third.next=fourth

print(linkedlist.head.data)
print(second.data)
print(third.data)
print(fourth.data)
#display linkedlist
while linkedlist.head!=None:
    print("|",linkedlist.head.data,"|",linkedlist.head.next,"->",end=" ")
    linkedlist.head=linkedlist.head.next


