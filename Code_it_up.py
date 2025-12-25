# lecture 1 - Installiation of python.

# #lecture 2 - print  function.
# print("hello world") #result = hello world
# a = 10
# b = 20
# c =  a+b
# print(c) #result = 30
# print(a+b)  #result = 30
# print("the sum of a and b is :",c) #result = the sum of a and b is 30
# print("the sum of",a,"and",b,"is",c) #result = the sum of 10 and 20 is 30

# a = "20"
# b = "30"
# c = a + b
# print(c)   #result = 2030
# print(a + b)  #result = 2030

# a = "Hello"
# b = "Aditya"
# c = a + b
# print(c) #result = HelloAditya
# print(a+b)  #result = HelloAditya

# lecture 3 - variable in python.
# rule 1 = A variable name must start with a letter or underscore.
# rule 2 =  can't start with a number.
# rule 3 = contain only alpha numeric characters and underscode.
# rule 4 = case sensitive
# rule 5 = can't be space among variable name


# #lecture 4 & lecture 5 - writing first python program & input function.
# a = input("Enter 1st number")
# b = input("Enter 2nd number")
# print(a+b)  #result = 1223, if a = 12 and b =23

# #input function accepts the input only in string format.So, for doing mathematical calculationwe need to first convert the input string type to int() type and the need to prerform the operations.

# a = int(input("Enter 1st number"))
# b = int(input("Enter 2nd number" ))
# c = a+b
# print("Addition of given numbers is",c) #result = Addition of given numbers is 46,     if a= 22 and b = 24

# name = input("Enter your name:")
# print("your name is",name)  #your name is Aditya.   if input name is Aditya.
# print("welcome Mr.",name)   #welcome Mr. Aditya.    if input name is Aditya.

# #lecture - 6 python operators.
# # operators are those who performs some specific operations 
# # 1.Arithmetic operator
# # 2.comparison/Relational operators
# # 3.Assignment operator
# # 4.Logical operator
# # 5.Identity operator
# # 6.Memberwise operator
# # 7.Bitwise operator

# #1 ARITHMETIC OPERATOR.............
# a = 4
# b = 2

# print(a+b) # a+b = 6 ,Adds two or more numbers.
# print(a-b) # a-b = 2 ,substract two or more numbers.
# print(a*b) # a*b = 8 ,multiplies two or more numbers.
# print(a/b) # a/b = 2.0 ,divides two or more numbers.
# print(a%b) # a%b = 0 ,Give remainder after dividing first number with secoond number.
# print(a**b) #a**b = 16 ,Returns exponential(power) value.
# print(a//b) #a//b = 2 ,Divides two numbers but gives the quotient but removes the decimal place.But in case if negative value it to floors the number to far from zero.


# #2 RELATIONAL OPERATOR...........
# # Returns only boolean i.e. true or false
# # >(Greater than) = checks whether first number is greater than second number.
# # >=(Greater than equal to) = check whether first number is greater than or equal to second number or not.
# # <(less than) = checks whether first number is smaller than second.
# # <=(less than or equal to) = checks whether first number is less than or equal to second number or not.
# # ==(Equal to) = checks whether first number is equal to second number.
# # != or <>(not equal to) = checks whether first number is not equal to second number.

# #3 ASSIGNMENT OPERATOR.........
# # =    Assigns value from right to left.........c = a + b assigns value of a + b into c.
# # +=(Add and asign) = It adds the right operand to left operand and assigns the value to left operand..........c +=a is equal to c = c + a
# # -= Subtract & Assign = It subtracts the right operand from left operand and assigns the value to left operand.............c -=a is equal to c = c - a
# # *= Multiply & Assign =  It multiplies the right operand with left operand and assigns the value to left operand................c ^ * =a is equal to c =c^ * a
# # /= Divide & Assign =  It divides left operand with the right operand and assign the value to left operand.............c /=a is equal to c = c / a
# # %= Modulus & Assign = It divides left operand with the right operand and assign the remainder value to left operand........c %= a is equal to c = c %a

#lecture - 7 Logical operator in python.
#4. Logical operator
#performs logical operations.
#and(logical And):It checks all the conditions with this and returns true if and only if all the conditions are "true".Any one false condition makes it "false".
#or(logical OR):It checks all the conditions with this and returns False if  any one among them is true.It will return false if not even one condition is true.
#not(logical NOT):This operator is used to reverse the output of logical condition.This means if some condition is true it will convert it to false and if some condition is false it will make it true.

# a = 5
# b = 10
# c = 8
# if(a>b and a>c):
#     print("A is the greatest number.")
# elif(b>c and b>a):
#     print("B is the greatest number.")
# elif(c>a and c>b):
#     print("C is the greatest number.")

# a = int(input())
# b = int(input())
# c = int(input())
# if(a>b and a>c):
#     print("A is the greatest number.")
# elif(b>c and b>a):
#     print("B is the greatest number.")
# elif(c>a and c>b):
#     print("C is the greatest number.")

# a = input()
# b = input()
# c = input()
# if(a>b and a>c):
#     print("A is the greatest number.")
# elif(b>c and b>a):
#     print("B is the greatest number.")
# elif(c>a and c>b):
#     print("C is the greatest number.")

# jab bhi input() wala i.e. 3rd wala scene hoga then wo ASCII(American Standard Code for Information Interchange) wala value leta h...........

# 33	! exclamation point
# 34	" double quotation	
# 35	# number sign
# 36	$ dollar sign	
# 37	% percent sign
# 38	& ampersand
# 39	' apostrophe	
# 40	( left parenthesis	
# 41	) right parenthesis
# 42	* asterisk	
# 43	+ plus sign	
# 44	, comma
# 45	- hyphen	
# 46	. period	
# 47	/ slash


#Digits
# 48	0	
# 49	1	
# 50	2
# 51	3	
# 52	4	
# 53	5
# 54	6	
# 55	7	
# 56	8
# 57	9	
# 58	: colon	
# 59	; semicolon
# 60	< less-than sign	
# 61	= equals sign	
# 62	> greater-than sign
# 63	? question mark	
# 64	@ at sign


#A to Z

# A: 65
# B: 66
# C: 67
# D: 68
# E: 69
# F: 70
# G: 71
# H: 72
# I: 73
# J: 74
# K: 75
# L: 76
# M: 77
# N: 78
# O: 79
# P: 80
# Q: 81
# R: 82
# S: 83
# T: 84
# U: 85
# V: 86
# W: 87
# X: 88
# Y: 89
# Z: 90 

#a to z

# a: 97
# b: 98
# c: 99
# d: 100
# e: 101
# f: 102
# g: 103
# h: 104
# i: 105
# j: 106
# k: 107
# l: 108
# m: 109
# n: 110
# o: 111
# p: 112
# q: 113
# r: 114
# s: 115
# t: 116
# u: 117
# v: 118
# w: 119
# x: 120
# y: 121
# z: 122 


# 123	{ left curly brace	
# 124	| vertical bar	
# 125	} right curly brace
# 126	~ tilde

# a=12
# b =13
# c= 34
# print((a>b) and (a>c))

#lecture - 8 Identity/membership/bitwise operator in python.
#5.Identity operator.
#used to determine whether a value is of a certain class or type. for example , we can use the identity operators with the built-in type() function to ensure that we are working the specific variable type.
# is = return true if both variable are the same object......X is y
# is not = return true if both variable are not the same object......x is not y


# x = 5
# print(type(x))
# if(type(x) is int):
#     print("true")
# else:
#     print("false")

# x = 5.4
# if(type(x) is not float):
#     print("true")
# else:
#     print("false")

# list = [1,2,3,4,5,6]
# a = 4
# b = 10
# print(a in list)
# print(b in list)
# print(a not in list)
# print(b not in list)

# x = 110000
# y = 111100

# print(x&y) 
# print(~x)
# print(x<<1)
  




#lecture 9:

# a = 10 
# b = 15
# print(a+b)
# c = a+b
# print(c)
# print(a-b)
# d = a-b
# print(d)
# print(a*b)
# e = a*b
# print(e)
# print(a/b)
# print(b/a)

# a = int(input())
# b = int(input())
# radius = int(input())
# side = int(input())
# area_of_rectangle = a*b
# print(area_of_rectangle)
# perimeter_of_rectangle = 2*(a+b)
# print(perimeter_of_rectangle)
# area_of_square = side*side
# print(area_of_square)
# perimeter_of_square = 4*side
# print(perimeter_of_square)
# area_of_circle= 3.141*radius*radius
# print(area_of_circle)
# circumference = 2*3.141*radius
# print(circumference)

# a = int(input("Enter your total unit of electricity consumption: "))
# total_price = 5*a
# print("total price: ",total_price)
# price_after_discount = total_price - 0.05*total_price
# print("price after discount: ",price_after_discount)

# english = int(input("Enter your marks: "))
# maths=  int(input("Enter your marks: "))
# hindi = int(input("Enter your marks: "))
# science =  int(input("Enter your marks: "))
# social_science =  int(input("Enter your marks: "))
# total_marks = english + maths + hindi + science + social_science
# print("sum of marks obtained in all the 5 subject is",total_marks)
# percentage = total_marks/5
# print(percentage)

# a = int(input())
# b = int(input())
# print(a)
# print(b)
# c = a
# a = b
# b = c

# print(a)
# print(b)


# a = int(input("total sales amount: "))
# profit = a*0.05
# print(profit)













# class Aditya():
#     def __init__(self,sal,ageee):
#         self.salary=sal
#         self.age=ageee
# e1=Aditya(22222,60)
# e2=Aditya(22000,19)

# print(e1.__dict__)
# print(e2.__dict__)




# class Aditya():
#     def __init__(self):
#         self.salary=22000
#         self.age=18
# e1=Aditya()
# e2=Aditya()

# print(e1.__dict__)
# print(e2.__dict__)





# class Aditya():
#     pass

# e1=Aditya()
# e2=Aditya()


# print(e1.__dict__)
# print(e2.__dict__)





# x = 23.00379064             #extraaaaaaaaaaaaaaaaaaaaaaaaa..............
# print(f"{x:.4}")





# class Aditya():
#     def __init__(self,sal,ageee):
#         self.salary=sal
#         self.age=ageee

#     def display(self):
#         print(f"salary is {self.salary} and age is {self.age}")

# e1=Aditya(22222,60)
# e2=Aditya(22000,19)

# print(e1.salary)
# print(e2.salary)
# print(e1.age)
# print(e2.age)

# e1.salary=34000      #updating attribute........
# print(e1.salary)

# e1.display()
# e2.display()









# class Aditya():
#     def __init__(self,nam,ageee):
#         self.name=nam
#         self.age=ageee


# e1=Aditya('jay',23)
# e2=Aditya('vikash',19)

# print(getattr(e1,'age'))
# print(e1.__dict__)
# setattr(e2,'name','balmukund')
# print(e2.__dict__)
# delattr(e1,'age')
# print(e1.__dict__) 
# print(hasattr(e2,'salary'))








# class Employee():
#     '''This is employee class for maintainig employee data'''
#     def __init__(self,nm,ag):
#         self.name=nm
#         self.age=ag

#     def display(self):
#         print(f"salary is {self.salary} and age is {self.age}")

# e1=Employee('Aditya',60)
# e2=Employee('Vaibhab',19)

# print(Employee.__doc__)
# print(Employee.__dict__)
# print(Employee.__name__)
# print(Employee.__module__)   #isi moduule me ye class present h..ye wahi batata h...kahi aur ye class present hota toh ye uska path de deta
# print(Employee.__bases__)




#How to check whether an object is present in a clas or not........
# class Aditya():
#     pass
# class Employee():
#     '''This is employee class for maintainig employee data'''
#     def __init__(self,nm,ag):
#         self.name=nm
#         self.age=ag

#     def display(self):
#         print(f"salary is {self.salary} and age is {self.age}")

# e1=Employee('Aditya',60)
# e2=Employee('Vaibhab',19)

# print(isinstance(e1,Employee))   #true bcz e1 is object of employee class
# print(isinstance(e1,Aditya))     #false bcz e1 is not an object of employee class it is an object of Aditya class..




# class Student:
#     def __init__(self,nm,m):
#         self.name=nm
#         self.marks=m

# std1=Student('Aditya',95)
# std2=Student('Raj',89) 
# std3=Student('Jay',79)

# print(std1.__dict__)

# std1.age = 20               #Instance variable.......
# print(std1.__dict__)

# std2.education='Intermediate'
# print(std2.__dict__)

# std3.name='jayraj'
# print(std3.__dict__)

# del std2.education
# print(std2.__dict__)

# del std2.name
# print(std2.__dict__)






# class Student:
#     def __init__(self,nm,m):
#         self.name=nm
#         self.marks=m
#     def display(self):
#         print(self.name,self.marks)

# std1=Student('Aditya',95)
# std2=Student('Raj',89) 
# std3=Student('Jay',79)

# std1.display()
# std2.display()
# std3.display()

# std1.marks =  80
# std1.display()












# class Student:
#     def __init__(self,nm,m):
#         self.name=nm
#         self.marks=m
#     def display(self):
#         print(self.name,self.marks)
#     def convert_data(self):
#         self.name = 'ABC'
#         self.marks = 0

# std1=Student('Aditya',95)
# std2=Student('Raj',89) 
# std3=Student('Jay',79)

# std3.convert_data()
# print(std3.__dict__)










# class Student:
#     def __init__(self,nm,m):
#         self.name=nm
#         self.marks=m
#     def display(self):
#         print(self.name,self.marks)
#     def convert_data(self):
#         self.name = input("Emter your name:")
#         self.marks = int(input("Enter your marks:"))

# std1=Student('Aditya',95)
# std2=Student('Raj',89) 
# std3=Student('Jay',79)

# std3.convert_data()
# print(std3.__dict__)





# class Student:
#     def __init__(self,nm,m):
#         self.name=nm
#         self.marks=m
#     def display(self):
#         print(self.name,self.marks)
#     def convert_data(self):
#         self.name = 'ABC'
#         self.marks = 0

# std1=Student('Aditya',95)
# std2=Student('Raj',89) 
# std3=Student('Jay',79)

# std3.convert_data()
# print(std3.__dict__)















# class Employee:
#     company_name="infosys"
#     def __init__(self,nm,sal):
#         self.name=nm
#         self.salary=sal


# e1=Employee("Aditya",90000)
# e2=Employee("Vaibhab",56000)

# print(Employee.company_name)       #yaha class se call kiye function ko...........
# print(e1.company_name)             #yaha object se call kiye h function ko............  #access karne ke liye class ka use kar sakte h aur object ka bhii...lekin modification karne ke liye class ka hi reference lena padega...object ke reference se nahi call karenge...
# Employee.company_name="TCS."        #yaha company name Infosys se change hokar TCS ho jayega sabke liye kyoki class i.e. Employee me change kiye h..
# print(Employee.company_name)
# e1.company_name="tata"
# print(e1.company_name)        #ye bss e1 ke liye comapany ka naam change hua h...
# print(e2.company_name)        #e2 ka company name pehle wala hi rahega

#sabke liye modification karna h toh class me modification karna hoga...agar object(here e1,e2)me assign karte h toh keval e1 ya e2 ke liye hi assign hoga...aur agar class me change karte h here employeeee...toh sbke liye change ho jayega...









# class Employee:
#     company_name="infosys"
#     def __init__(self,nm,sal):
#         self.name=nm
#         self.salary=sal
#     @classmethod
#     def get_company_name(cls):
#         print(f"company name is:",cls.company_name)


# e1=Employee("Aditya",90000)
# e2=Employee("Vaibhab",56000)

# Employee.get_company_name()






# class Employee:
#     def setName(self,nm):      #setter method
#         self.name = nm

#     def getName(self):           #getter method
#         print("The name is:",self.name)

# e1=Employee()
# e2=Employee()
# e1.setName(input("Enter the name:"))
# e2.setName(input("Enter the name:"))
# print("e1 object is:",e1.__dict__)
# print("e2 object is:",e2.__dict__)
# e1.getName()
# e2.getName()



# class Bank:
#     bank_name="BOI"
#     rate_of_interest=12.25
#     @staticmethod
#     def simple_interest(prin,n):
#         si=(prin*n*Bank.rate_of_interest)/100

# prin=float(input("enter principal amount:"))
# n=int(input("enter number of years:"))
# Bank.simple_interest(prin,n)




# class Computer(object):
#     def __init__(self):
#         self.ram='8gb'
#         self.storage='512gb'
#         print("Computer class constructor caled")

# class Mobile(Computer):
#     def __init__(self):
#         super().__init__
#         self.model='iphone X'
#         print("mobile class constructor ccalled")

# apple=Mobile()
# print(apple.__dict__)


















#lecture 10  Control statement in python..........
# Python statements are executed one by one in the same order as they appear in the program. But there may be some requirement when we want to execute the statements based upon a condition. Even there may be some situation where we want to execute a single statement or multiple statement (Block of statement) "n" times till the condition is true. So in order to control the flow of execution of the program Python provides us Control Statements.
# There are two types of control statements:
# 1. Selection statement
# a. if
# 2. Looping condition
# a. while
# b. for


# 1. Selection statement
# Selection statements are used to select the statements based on a condition. In other words we can say that if there is some condition based upon which it is decided that whether a statement will be executed or not, then this is called Selection Statement. Python provides us "if" selection statement.
# 2. Looping Statement
# Looping statements are used to execute a single statement or a block of statement (Multiple Statement) "N" times till the condition is true. Looping statement keeps on executing the statement till the given condition is true. It stops working at the moment when the condition لا
# become false 

#question .check wheather a number is even or odd..




#lecture 11


# a = int(input("enter yor age: "))
# if a >= 18:
#     print("Eligible for voting")
# else:
#     print("not Eligible for voting")

# a=int(input("Enter a:"))
# b=int(input("Enter b:"))

# if(a>b):
#     print(a,"is the greatest no.")
# else:
#     print(b,"is the grewatest no.")


#lecture 12
# a = int(input("Enter the no.to check:"))
# if(a>0):
#     print("a is positive")
# elif(a==0):
#     print("a is zero")
# else:
#     print("a is negative ")

# a= int(input("a:"))
# b=int(input("b:"))
# c=int(input("c:"))

# if(a>b and a<c) or (a<b and a>c):
#     print("a is the middle no.")
# elif(b>a and b<c) or (b<a and b>c):
#     print("b is the middle no.")
# else:
#     print("c is the greatest no.")




# english = int(input("Enter your marks: "))
# maths=  int(input("Enter your marks: "))
# hindi = int(input("Enter your marks: "))
# science =  int(input("Enter your marks: "))
# social_science =  int(input("Enter your marks: "))
# total_marks = english + maths + hindi + science + social_science
# percentage = total_marks/5
# print(percentage)

# if percentage>=80:
#     print("Grade A")
# elif percentage>=60:
#     print("Grade B")
# elif percentage>=40:
#     print("grade C")
# else:
#     print("Grade D")


#lecture = 13 ..
# for and while loop

# a=1
# while a<=10:
#     print("aditya",a)
#     a=a+1

# a=2
# while a<=20:
#     print(a)
#     a=a+2
    
# a=10
# while a>=1:
#     print(a)
#     a=a-1

#lecture 14........
# i=1
# while i<=10:
#     print(i)
#     i=i+1


#lecture 15..............
# n=int(input("Enter a number upto you want to print from 1 with an increament of one:"))
# i=1
# while i<=n:
#     print("Aditya",i)
#     i=i+1



#lecture 16.........

# i=10
# while i>=1:
#     print("Aditya",i)
#     i=i-1



# n=int(input("Enter a number from where you want to print till 1 with an decrement of one:"))
# i=n
# while i>=1:
#     print("Aditya",i)
#     i=i-1


#lecture 17...........
# sum of n number:
# n=int(input("NO.upto which you want to sum:"))
# i=1
# sum=0
# while i<=n:
#     sum=sum+i
#     i=i+1
# print("sum",sum)


#lectur 18.....
# print the sum of square
# n=int(input("NO.upto which you want to sum:"))
# i=1
# sum=0
# while i<=n:
#     sum=sum+i**2                     #maine khud kiya...
#     i=i+1
# print(sum)



# #print  the sum of cubes
# cube=0
# i=0
# n=int(input("NO.upto which you want to cube:"))
# while i<=n:
#     cube=cube + i**3
#     i=i+1
#     print("CUBE",cube)




#lecture 19.......
# print only even no. between 1 to n
# n=int(input("Enter your number:"))
# i=2
# while i<=n:
#     print(i)
#     i=i+2


# n=int(input("Enter your number:"))
# i=1
# while i<=n:
#     if i%2==0:
#         print(i)
#     i=i+1



#lecture 20..

# sum of first n even number:
# n=int(input("Enter the number upto you want to print:"))
# i=2
# sum=0
# while i<=n:
#     sum=sum+i
#     i=i+2
# print(sum)
    

# n=int(input("Enter the number upto you want to print:"))
# i=1
# sum=0
# while i<=n:
#     if i%2==0:
#         sum=sum+i
#     i=i+1

# print(sum)


#lecture 22
# WAP to find sum of First n Even Numbers.

# n=int(input("How many Even Numbers you want to add: "))
# i=1
# sum=0
# count=0
# while(count<n):
#     if(i%2==0):
#         sum = sum + i
#         count = count + i
#     i=i+1

# print("Sum of Even Numbers=",sum)


#lecture 22
# find the sum of digits of a number
# i=int(input())
# sum=0
# while(i>0):
#     sum=sum+ i%10
#     i=i//10
# print("Sum of Digit=", sum )


#lecture 23
#to find square of digits of a number.......
# n=int(input("enter "))
# sum=0
# while n>0:
#     sum= sum + (n%10)*(n%10)
#     n=n//10
# print("Sum of square of digit is:",sum)
    

#lecture 24
#to find cube of digit of a number...
# n=int(input("enter "))
# sum=0
# while n>0:
#     sum = sum + (n%10)**3
#     n=n//10
# print("sum of cube of digit of the given number is.",sum)


#lecture 25
# n=int(input("enter "))
# original = n
# sum=0
# while n>0:
#     sum = sum + (n%10)**3
#     n=n//10
# if (sum==original) :
#     print("Number is armstrong")
# else:
#     print("NO,it is not an armstrong number")


#Lecture 26

#lecture 27
#product of digit
# n= int(input("Enter a number:"))
# prod = 1
# i=0
# while n>i:
#     prod =prod* (n%10)
#     n = n//10
    
# print(prod)

#lecture 27
#reversing a number:
# n = int(input())
# reve = 0
# while n>0:
#     rev = reve*10 + n%                      #my method
#     n=n//10
#     print(rev,end="")



#lecture 28
# Palindrome or not
# no. ka reverse is same number

# n = int(input("Enter A number: "))
# rev= 0
# x=n
# while n>0:
#     rev = (rev*10) + n%10
#     n = n//10
#     print(rev,end="")
# if x==rev:
#     print("palindrome")
# else:
#     print("not a palindrome")


age = 15
if age < 18:
    raise Exception("Age must be 18 or above")










