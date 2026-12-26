##Method of list object
# print(dir(list))

# help(list)

'1. .append() --> add an element at the end of list'
# a=[10,20,30,40,50]
# a.append(60)
# print(a)

'3. .clear() --> remove all elements from the list'
# a=[10,20,30,40,50]
# a.clear()
# print(a)

'3. .count() --> count the number of occurrences of an element in the list'
# a=[10,20,30,40,50,10,20,10]
# a.count(10)
# print(a.count(10))

'4. .extend() --> add multiple elements and iterable at the end of list'
# a=[10,20,30,40,50]
# a.extend([60,70,80])
# print(a)

# a=[10,20,30,40]
# a.extend(range(100,1000,100))
# print(a)

# a=[10,20,30,40,50]
# a.extend("hello")
# print(a) 

'5. .index() --> give the index value of list'
# a=[10,20,30,40,10]
# print(a.index(30))

'6. .insert() --> add any element in any postion with the help of index + value of list '
# a=[10,30,40,50]
# a.insert(1,20)
# print(a)

'7. .pop() --> removes the element at the specified element in index'
# a=[10,20,30,40]
# a.pop(3)
# print(a)

'8. .remove() -->removes the element at the specified element'
# a=[10,20,30,40]
# a.remove(20)
# print(a)

'9. .reverse() -->reverse the element of list'
# a=[10,22,3030,94,1]
# a.reverse()
# print(a)

'10. .sort() --> arrange the element in assending order of list '
# a=[10,22,3030,94,1]
# a.sort()
# print(a)


'reverse the list '
# a=[10,23,67,12,45,23,90]
# b=[]
# for i in range(len(a)-1,-1,-1):
#     b.append(a[i])

# if a==b:
#     print("palindromic list")
# else:
#     print("not a palindromic list")

# a=[20,10,30,40,30,10,20]
# b=[]
# for i in range(len(a)-1,-1,-1):
#     b.append(a[i])

# if a==b:
#     print("palindromic list")
# else:
#     print("not a palindromic list")


a=[10,20,30,30,20,10]
v=len(a)-1
for i in range(0,len(a)//2):
    if a[i]==a[v]:
        v=v-1
    else:
        print("not a palindrome")
        break
else:
    print("palindrome")