#_Apple_Fruit=10
# print(_Apple_Fruit)

#data type
# int
# float
# str
# bool

#operators
# birth_year=2005
# current_year=2026
# age=current_year - birth_year
# print(age)

# current_age=21
# maximum_age=60
# estimated_amoumt=100
# total_amount=((maximum_age-current_age)*365)*estimated_amoumt
# print(total_amount)

# current_age=21
# maximum_age=60
# litre_per_day=2
# year_left=maximum_age-current_age
# days=year_left*365
# total_litre=days*litre_per_day
# print(total_litre)

# total_KM=1000
# mileage=20
# petrol_price=102
# fuel_needed=total_KM/mileage
# toatal_cost=fuel_needed*petrol_price
# print(toatal_cost)

# daily_data_usage=2
# day_per_month=30
# monthly_data_usage=day_per_month*daily_data_usage
# print(monthly_data_usage)

# current_age=21
# days=current_age*365
# print(days)

# original_price=1000
# discount_percentage=30
# discount_price=(discount_percentage/100)*1000
# amount=original_price-discount_price
# print(amount)

# x=5
# y=10
# if x>y:
#  print("x is greater than y")
# elif x<y:
#  print("x is less than y")
# else:
#  print("x is equal to y")  


# letter=input("enter=")
# if letter==("a"or"e"or"i"or"o"or"u"):
#     print("it is a vowels")
# else:
#     print("it is a consonents")    


# mark=int(input("enter the mark="))
# if mark==100:
#     print("s")
# elif mark<100 and mark>=90:
#     print("A") 
# elif mark>=80 and mark<=89:
#     print("B")
# elif mark>=70 and mark<=79:
#     print("C")
# elif mark>=60 and mark<=69:
#     print("D")
# elif mark>=50 and mark<59:
#     print("E")       
# else:
#     print("fail")           


# x=float(input("enter the total banana dozen cost="))
# y=float(input("enter the sold cost of banana="))
# profit=(y*12)-x
# if profit > x:
#     print("profit")
# else:
#     print("loss")    


# student_type=input("Enter the student type=")
# if student_type=="mngt ds":
#     tution_fee=float(input("Enter the tution fee="))
#     bus_fee=float(input("Enter the bus fee="))
#     total_fee=tution_fee+bus_fee
#     print(total_fee)
# elif student_type=="mngt hstl":
#     tution_fee=float(input("Enter the tution fee="))
#     hostel_fee=float(input("Enter the hostel fee="))                 
#     total_fee=tution_fee+hostel_fee
#     print(total_fee)  
# else:
#     print("student_type is error")    
    
# limit=10000
# acc_bal=float(input("balance="))
# withdraw_amount=input("Enter the amount=")
# if withdraw_amount>limit:
#     print("withdrawal limit reached ")
# elif withdraw_amount>acc_bal:
#     print("Insufficient balance")
# else:
#     print("error")    


# account_balance = 10000

# ATM_Pin = int(input("Enter the PIN = "))
# if ATM_Pin == 4073:
#     print("continue")
#     withdrawel_amount = float(input("Enter the withdrawel amount : "))
#     if (withdrawel_amount > account_balance) and (withdrawel_amount > 0):
#         print("Insufficient funds or Wrong input")
#     elif withdrawel_amount==0:
#         print("Invalid Amount")    
#     else :
#         print("withdraw Successfull = ",withdrawel_amount)
#         print("Account balance =",account_balance - withdrawel_amount)
# else :
#     print("Wrong PIN")


# Age=int(input("Enter your age"))
# if Age<5:
#     print("Free ticket")
# elif Age<17:
#     print("Child ticket")
# elif Age<60:
#     print("Adult ticket")
# else:
#     print("Senior citizen")            


# show_time=input("Enter the time=")
# Age=(input("Enter your age="))
# morning=-50
# if Age<5:
#     print("Free ticket")
# elif Age<17:
#     print("Child ticket")
#     if show_time==morning:
#         print("you have discount on your ticket")
#     else:
#         print("Normal ticket")    
# elif Age<60:
#     print("Adult ticket")
#     if show_time==morning:
#         print("you have discount on your ticket")
#     else:
#         print("Normal ticket")   
# elif Age>60:
#     print("senior ticket")     
#     if show_time==morning:
#         print("you have discount on your ticket")
#     else:
#         print("Normal ticket") 
# else:
#     print("The ticket is unavailable")        


                                             # LOOP

# sum=0
# for i in range(1,101):
#     if i%2!=0:
#         print(i)
#         sum=sum+i
# print(sum)
                
# for i in range(1,101):
#      if i%2==0:
#         print(i)     
   
# sum=0
# for i in range(1,11):
#     sum=sum+5
#     print(i, "x 5 =" ,sum)

# for i in range(1,10):
#     print("*"*i)

# for i in range(0,10):
#     i=10-i
#     print(i*"*")

# WHILE

# sum=0
# i=1
# while i<=100:
#     if i%2!=0:
#         print(i)
#         sum=sum+i
#     i=i+1
# print(sum)

# sum=0
# i=1
# while i<=100:
#     if i % 2==0:
#         print(i)
#         sum=sum+i
#     i=i+1
# print(sum)

# sum=0
# i=1
# while i<=10:
#     sum=sum+5
#     print(i,'x','5','=',sum)
#     i=i+1

# i=1
# while i<=5:
#     print('*'*i)
#     i=i+1

# i=1
# while i<=5:
#     print('*'*(6-i))
#     i=i+1

# Total_seats=30
# Available_seat_number=(1,2,5,8,10,12,15,16,18,25)
# for i in range(1,31):
#       print("please select your seat number:",)
#       seat_booking=input("Enter the seat number:")
#       if seat_booking==Available_seat_number:
#          print("This seat is available")
#       else:
#          ("This seat is not available")    
    
    
# a=int(input("Enter the number"))
# a1=0
# a2=1
# if a<=0:
#     print("please enter the positive integer")
# elif a==1:
#     print(a1)
# else:
#     print(a1) 
#     print(a2)      
#     for i in range(2,a):
#      a3=a1+a2
#      print(a3)
#      a1=a2
#      a2=a3

                                      # LIST 
# slicing

# list=[0,2,4,6,8]
# print(list[4])
# print(list[1:3])

# operators

# a=[1,2,3,0]
# b=[5,6,7,8]
# print(a+b)
# print(a*3)

# membership (in or not in)

# Fruits=['Apple','Mango','Grapes']
# print('Apple' in Fruits)
# print('orange' not in Fruits)

# comparison

# list1=[1,3,5]
# list2=[2,4,6]
# print(list1==list2)
# print(list1!=list2)
# print(list1<list2)
# print(list1<=list2)
# print(list1>list2)
# print(list1>=list2)

# list1=[1,3,5]
# list2=[2,4,6]
# print(list1[2])
# print(list2[0:2])
# print(list1+list2)
# print(list2*4)
# print(1 in list1)
# print(5 not in list2)
# print(list1==list2)
# print(list1!=list2)
# print(list1<list2)
# print(list1<=list2)
# print(list1>list2)
# print(list1>=list2)

# list methods

# list=[1,2,3,4,5]
# list.append(6)
# print(list)
# list.insert(3,7)
# print(list)

# list1=[1,3,5]
# list2=[2,4,6]
# list3=[1,2,3,4,5]
# list1.extend(list2)
# list2.extend(list3)
# print(list1)
# print(list2)
# print(list3)

# list=[1,2,3,4,5]
# list.remove(3)
# print(list)

# list=[1,2,3,4,5]
# list.pop(3)
# print(list)

# list=[1,2,3,4,5,2,2,3]
# print(list.count(3))
# list.clear()
# print(list)

# list=[1,2,3,4,5,1,2,3]
# list.remove(5)
# print(list)

# list1=[1,2,3,4,5]
# list2=list1.copy()
# print(list2)

# list1=[5,4,3,2,1]
# list1.sort()
# print(list1)

# list1=[1,2,3,4,5]
# list1.reverse()
# print(list1)

# num=[1,2,3,4,5,6,7,8,9]
# def function(x):
#     return x*2
# result=list(map(function,num))
# print(result)

# num=[1,2,3,4,5,6,7,8,9]
# result=list(filter(lambda x:x%2==0,num))
# print(result)

# from functools import reducenum))
# print(result)
# result=reduce(lambda a,b:a+b,result)
# print("Total:",result)

# from functools import reduce
# num=[1,2,3,4,5,6,7,8,9,10]
# result=list(filter(lambda x:x%2!=0,num))
# print(result)
# result=reduce(lambda a,b:a+b,result)
# print("Total:", result)

# palindrome
# word=input("Enter the word:")
# if word==word[::-1]:
#     print(word,"is a palindrome")
# else:
#     print(word,"is not a palindrome")    

# word=input("Enter the word:")
# rev=""
# for ch in word:
#     rev=ch+rev
# if word==rev:
#        print(word,"is a palindrome")
# else:
# num=[1,2,3,4,5]
# result=reduce(lambda a,b:a+b,num)
# print(result)

# from functools import reduce
# num=[1,2,3,4,5,6,7,8,9,10]
# result=list(filter(lambda x:x%2==0,
#      print(word,"is not a palindrome") 

# def isAnagram(s,t):
#     len(s)=len(t):
#       return False
#    return sorted(s)=sorted(t)
# s=input("Enter the first string")
# t=input("Enter the first string")
# print("Are the two")



# a=[1,2,2,4]
# b=[1,2,5]
# res=[]
# for i in a:
#     if i in b and i not in res:
#      res.append(i)
# print(res)
  
# a=[1,2,2,4]
# b=[1,2,5]
# res=[]
# for i in a:
#     if i not in res:
#         res.append(i)
# for i in b: 
#     if i not in res:
#         res.append(i)
#         print(res)               

       
# def isAnagram(s, t):
#     if len(s) != len(t):
#         return False
#     return sorted(s) == sorted(t)
# s=input("Enter the first string: ")
# t=input("Enter the second string: ")
# print("Are the two strings anagrams?", isAnagram(s, t))

# n=int(input("enter the number :"))
# if n!=0:
#     if n==1:
#         print(n)
#         if n==2:
#             print(n)
#         dp=[1]*n
#         dp[1]=2
#         for i in range(2,n):
#             dp[i]=dp[i-1]+dp[i-2]
#         print(dp[-1])
#         print("no steps")

# nums = [0, 1, 3]
# def missingNumber(nums):
#     n = len(nums)
#     expected_sum = n * (n + 1) // 2
#     actual_sum = sum(nums)
#     return expected_sum - actual_sum

# print("The missing number is:", missingNumber(nums))


# nums = [0, 1, 2,4]
# n = len(nums)
# expected_sum = n * (n + 1) // 2
# actual_sum = sum(nums)
# missing_number = expected_sum - actual_sum
# print("The missing number is:", missing_number)

# nums=[2,2,1,1,1,2,2]
# for num in nums:
#     if nums.count(num)>len(nums)//2:
#         print(num)
# #         break

# s="hello world"
# strip=s.strip()
# # split=s.split()
# # len(split[-1])
# print(len(strip))



# s="Hello World"
# strip=s.strip()
# split=strip.split()
# print(len(split[-1]))


# a=[1,2,3,4,5]
# b=[1,2,6,4,5]
# res=[]
# for i in a:
#     if i in b and i not in  res:
#         res.append(i)
# print(res)



# a=[1,2,3,4,5]
# b=[1,2,6,4,5]
# res=[]
# for i in a:
#     if i not in res:
#         res.append(i) 
# for i in b:
#     if i not in res:
#         res.append(i)   
# print(res)

# l1=[1,2,3,4,5]
# l2=[1,2,6,4,5]

# m=l1+l2
# m.sort()
# # print(m)
# m=["h","e","l","l","o"]
# l=0
# r=len(m)-1
# while l<r:
#     m[l],m[r]=m[r],m[l]
#     l+=1
#     r-=1    
# print(m)

# nums=[1,1,1,2,2,3,4,5,6,7,8,9]
# for i in nums:
#     if nums.count(i)==1:
#         print(i)
#         break

# num=int(input("Enter the number"))
# if num==0:
#      print(0)
# else:
#     print(1+(num-1)%9)
