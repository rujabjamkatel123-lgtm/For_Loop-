#1 
for i in range(1,6):
    print(i)
    if i%2==0:
        print(f'Number {i} is even')
    else:
        print(f'Number {i} is odd')

#2
total=0
list=[10,20,30,40]
for i in list:   
    total+=i
    print('added',i,'total is',total)
print('total sum: ',total)

#3
print("----Email Greeting Generated-----")
students_name=["Ram","Hari","Sita"]
for i in range(len(students_name)):
    print('Hi',students_name[i],'your course approvel is ready')
    

#4
print('------Book Chapter Summery-------')
chapter=[45,30,50,40]
count=0
for i in range(len(chapter)):
    count+=1
    print('chapter',count, 'has',chapter[i],'pages')

#5
count=1
list=[4,5,3,2]
for i in list:
    count= count*i
print(count)

#6
for i in range(1,11):
    print(f'{11}','*',i,'=',11*i)

#7
students=[{'name' : 'ram', 'math_grade' : 43}]
students=[{'name' : 'hari', 'math_grade' : 65}]
students=[{'name' : 'sita', 'math_grade' : 90}]
for i in students:
    if  i['math_grade']>70:
         i['status']='approved'
    else:
        i['status']='rejected'

#8
list1=[1,2,3,4,5]
list2=[3,4,5,6,7]
for i in list1 :
    for j in list2:
        if i==j:
            print(i)
    
#9
lst=[1,2,3,4]
for i in lst:
    if i==2 or i==3:
        continue
    else:
        print(i)

#10
lst=[1,2,3,4]
for i in lst:
    if i==3:
        continue
    else:
        print(i)

#11
lst=[1,2,3,4]
for i in lst:
    if i==3:
        lst.remove(3)
lst.insert(1,'a')
print(lst)


#12
odd=[]
even=[]
list=[1,2,3,4,5]
for i in list:
    if i%2==0:
        even.append(i)
    else:
        odd.append(i)
print(even)
print(odd)

#13
flag=False
user=int(input("Enter an number: "))
for i in range(2,user):
    if user%i == 0:
        flag=True
        break

if flag:
    print("not prime ")
else:
    print("Prime")

#14
string=[]
integer=[]
list=[1,2,3,4,'a','b']
for i in list:
    if type(i)==str:
        string.append(i)
    else:
        integer.append(i)
print(string)
print(integer)


#15
intgr=0
string=0
program='rcb 1 2 3 4 5 ram shyam '
for i in program:
    if i.isdigit():
        intgr+=1
    else:
        string+=1

print(intgr,'digits')
print(string,'letters')



#16
user_name='rujab'
passwordn='rujab123'
for i in range(1,4):
    username=input("Enter your username: ")
    password=input("Enter your password: ")
    if username == user_name and password==passwordn:
        print("Welcome")
        break
    else:
        print("Wrong")
    if i==3:
        print("Blocked")




# 17
user=(input("Enter a number: "))
for i in user:
    inte=int(i)
    if inte%2==0:
        print("Even number")
    else:
        print("Odd number")


# 18
factorial=1
number=int(input("Enter an number: "))
for i in range(1,number+1):
    factorial*=i
print(factorial)

#19
number=[1,2,3,4,5,6,7,8]
for num in number:
  print(f'Multiple of number{num}')
  for i in range(1,11):
        print(f'{num}*{i}={num*i}')
print()

#20
lst=[1,2,3,4]
for i in lst:
    if i==2 or i==3:
        continue
    else:
        print(i)


# 21
start=int(input("Enter a start number: "))
end=int(input("Enter a end number: "))
odd=0
for i in range(start, end+1):
    if i%2==0:
        continue
    else:
        odd+=i
print(odd)


#22
start=int(input("Enter a start number: "))
end=int(input("Enter a end number: "))
even=0
for i in range(start, end+1):
    if i%2==0:
       even+=i
print(even)

#23
count=0
string=input("Enter an string: ")
for i in string:
    if i==" ":
        count+=1
print(count)

24
lst=[1,2,3,4]
cube=[]
for i in lst:
    cube.append(i**3)
print(cube)

#25
a="programming"
reversed= " "
for i in a :
    reversed= i+reversed
print(reversed)

#26
for i in range(0,50):
    if i>7:
        continue
    else:
        print(i)

#27
a='python'
for i in a:
    print(i)

#28
a=["ram","shyam",1,2]
for i in a:
    if type(i)==str:
        print('hello!,',i)

#29

    
# 30
numbers=[1,2,3,4,5]
squares=[]
for i in numbers:
    squares.append(i**2)
print(squares)

# 31
lst1=[111,32,-9,-45,-17,9,85,-10]
lst2=[]
for i in lst1:
    if i>0:
        lst2.append(i)
print(lst2)

# 32
lists=[0,1,2,3,4,5,6]
for i in lists:
    if i==3 or i==6:
        continue
    else:
        print(i)

#33 
list1=[1,2,"hello",(1,2)]
list2=[]
for i in list1:
    list2.append(type(i))
print(list2)

#34
a=[1,2,3,4,5]
for i in a:
    print(i)
else:
    print("Done")

# 35
for i in range(105,6,-1):
    print(i)


# 36
string="py;th*o:n!;py*t*h:o!n"
bad_char=[';',':','!',"*"]
result=""
for i in string:
    if i in bad_char:
        continue
    else:
        result += i
print(result)


# 37
numbers=[1,2,3,4,5,6,7,8,9,10]
even_num=0
odd_num=0
for i in numbers:
    if i%2==0:
        even_num+=1
    else:
        odd_num+=1

print(even_num)
print(odd_num)


# 38
total=0
for i in range(3,100):
    if i%3==0 or i%5==0:
        total+=i
print(total)


# 39
even_sum=0
odd_sum=0
for i in range(1,100):
    if i%2==0:
        even_sum+=i
    else:
        odd_sum+=i
print(even_sum)
print(odd_sum)

# 40

text = input("Enter a word or number: ")
is_palindrome = True

for i in range(len(text) // 2):
    if text[i] != text[-(i + 1)]:
        is_palindrome = False
        break

if is_palindrome:
    print(f"'{text}' is a palindrome")
else:
    print(f"'{text}' is not a palindrome")


# 41
num = int(input("Enter a number: "))
sum_of_powers = 0
num_str = str(num)
n = len(num_str)

for digit in num_str:
    sum_of_powers += int(digit) ** n

if sum_of_powers == num:
    print(f"{num} is an Armstrong number")
else:
    print(f"{num} is not an Armstrong number")


# 42
text = input("Enter a string: ")
result = ""
vowels = "aeiouAEIOU"

for ch in text:
    if ch not in vowels:
        result += ch

print("String after removing vowels:", result)
