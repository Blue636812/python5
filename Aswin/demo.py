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

# num=[1,2,3,4,5]
# def containsDuplicate(nums):
#     seen = set()
#     for num in nums:
#         if num in seen:
#             return True
#         seen.add(num)
#     return False
# print(containsDuplicate(num))

# num=[1,2,2,3,4,4,5]
# for i in num:
#     if num.count(i)==1:
#         print(i)
        
# price=[7,1,5,3,6,4]
# def maxProfit(prices):
#     min_price = float('inf')
#     max_profit = 0
#     for price in prices:
#         if price < min_price:
#             min_price = price
#         elif price - min_price > max_profit:
#             max_profit = price - min_price
#     return max_profit  
# print(maxProfit(price)) 

# mark=int(input("enter the mark="))
# if mark>=40:
#     result="pass"
# else:    result="fail"
# print(result)

# Convert Celsius to Fahrenheit

# for celcius in range(0, 101, 10):
#     fahrenheit=(celcius*9/5)+32
#     print(celcius,"-",fahrenheit,end=",")

     
# class BankAccount:
#     def __init__(self,name,balance):
#         self.name=name
#         self._balance=balance 
#     def deposit(self,amount):
#         self._balance+=amount
#         print("Deposit successful. Current balance:",self._balance)
#     def withdraw(self,amount):
#         if amount<=self._balance:
#             self._balance-=amount
#             print("Withdrawal successful. Current balance:",self._balance)
#         else:
#             print("Insufficient balance.")

#     def show_balance(self):
#         print("Current balance:",self._balance)
        

# class SavingsAcc(BankAccount):
#     def withdraw(self,amount):
#         if amount<=self.__balance:
#             self.__balance-=amount
#             print("Withdrawal from savings account:",self.__balance)
#         else:
#             print("Insufficient balance.")

# class CurrentAcc(BankAccount):
#     def withdraw(self,amount):
#         if amount<=self.__balance:
#             self.__balance-=amount
#             print("Withdrawal from current account:",self.__balance)
#         else:
#             print("Insufficient balance.")



# name=input("enter the name:")
# balance=int(input("enter the balance"))
# print("1.savings account 2.current account")
# account_type=int(input("enter the account type:"))
# if account_type==1:
#     s=SavingsAcc(name,balance)
# elif account_type==2:
#     s=CurrentAcc(name,balance)


# s=BankAccount(name,balance)
# while True:
#     print("\n1.deposit 2.withdraw 3.check balance 4.exit")
#     choice=int(input("Enter your choice:"))
#     if choice==1:
#         amount=int(input("Enter the amount to deposit:"))
#         s.deposit(amount)
#     elif choice==2:
#         amount=int(input("Enter the amount to withdraw:"))
#         s.withdraw(amount)
#     elif choice==3:
#         s.show_balance()
#     elif choice==4:
#         print("Thank you for using our service.")
#         break
#     else:
#         print("Invalid choice. Please try again.")


# from sklearn.naive_bayes import abstractmethod
# from abc import ABC

# class shape(ABC):
#     @abstractmethod
#     def area(self):
#         pass

# class square(shape):
#     def __init__(self,side):
#         self.side=side
#     def area(self):
#         self.side*self.side
        
# class circle(shape):
#     def __init__(self,r):
#         self.radius=r
#     def area(self):
#         3.14*self.radius*self.radius

# square=square(2)
# circle=circle(3)
# print("area of square:",square.area())
# print("area of circle:",circle.area())
  
# from abc import ABC, abstractmethod

# #Abstract Class
# class Vehicle(ABC):
#     def __init__(self, number, total_seats):
#         self.number = number
#         self.total_seats = total_seats

#     @abstractmethod
#     def calculate_fare(self):
#         pass

#     def show_details(self):
#         print("Bus Number:", self.number)
#         print("Total Seats:", self.total_seats)


# #LuxuryBus
# class LuxuryBus(Vehicle):
#     def calculate_fare(self):
#         return 500


# #OrdinaryBus
# class OrdinaryBus(Vehicle):
#     def calculate_fare(self):
#         return 200


# #Seat Manager 
# class SeatManager:
#     def __init__(self, total_seats):
#         self.__total_seats = total_seats
#         self.__booked = []

#     def book_seat(self):
#         if len(self.__booked) < self.__total_seats:
#             seat_no = len(self.__booked) + 1
#             self.__booked.append(seat_no)
            

# from abc import ABC, abstractmethod

# #Abstract Class
# class Vehicle(ABC):
#     def __init__(self, number, total_seats):
#         self.number = number
#         self.total_seats = total_seats

#     @abstractmethod
#     def calculate_fare(self):
#         pass

#     def show_details(self):
#         print("Bus Number:", self.number)
#         print("Total Seats:", self.total_seats)


# #LuxuryBus
# class LuxuryBus(Vehicle):
#     def calculate_fare(self):
#         return 500


# # STEP 7: OrdinaryBus
# class OrdinaryBus(Vehicle):
#     def calculate_fare(self):
#         return 200


# #Seat Manager (Encapsulation)
# class SeatManager:
#     def __init__(self, total_seats):
#         self.__total_seats = total_seats
#         self.__booked = []

#     def book_seat(self):
#         if len(self.__booked) < self.__total_seats:
#             seat_no = len(self.__booked) + 1
#             self.__booked.append(seat_no)
#             return seat_no
#         else:
#             return None

#     def cancel_seat(self, seat_no):
#         if seat_no in self.__booked:
#             self.__booked.remove(seat_no)
#             print("Seat", seat_no, "cancelled successfully.")
#         else:
#             print("Invalid seat number!")

#     def available_seats(self):
#         return self.__total_seats - len(self.__booked)


# #Passenger Class
# class Passenger:
#     def __init__(self, name, age):
#         self.name = name
#         self.age = age

#     def show(self):
#         print("Passenger Name:", self.name)
#         print("Age:", self.age)


# #Ticket Class
# class Ticket:
#     def __init__(self, passenger, bus, seat, fare):
#         self.passenger = passenger
#         self.bus = bus
#         self.seat = seat
#         self.fare = fare

#     def show_ticket(self):
#         print("\n------ TICKET ------")
#         self.passenger.show()
#         print("Bus Number:", self.bus.number)
#         print("Seat Number:", self.seat)
#         print("Fare:", self.fare)
#         print("--------------------")

# print("Select Bus Type")
# print("1. Luxury Bus")
# print("2. Ordinary Bus")

# choice = int(input("Enter choice: "))

# if choice == 1:
#     bus = LuxuryBus("TN01LB1234", 5)
# else:
#     bus = OrdinaryBus("TN01OB5678", 5)

# seat_manager = SeatManager(bus.total_seats)
# tickets = []

# while True:
#     print("\n1. Available Seats")
#     print("2. Book Seat")
#     print("3. Cancel Seat")
#     print("4. Show Tickets")
#     print("5. Exit")

#     option = int(input("Enter option: "))

#     if option == 1:
#         print("Available Seats:", seat_manager.available_seats())

#     elif option == 2:
#         name = input("Enter passenger name: ")
#         age = int(input("Enter age: "))

#         seat = seat_manager.book_seat()

#         if seat is None:
#             print("Bus Full!")
#         else:
#             passenger = Passenger(name, age)
#             fare = bus.calculate_fare()
#             ticket = Ticket(passenger, bus, seat, fare)
#             tickets.append(ticket)
#             ticket.show_ticket()

#     elif option == 3:
#         seat_no = int(input("Enter seat number to cancel: "))
#         seat_manager.cancel_seat(seat_no)

#     elif option == 4:
#         if not tickets:
#             print("No tickets booked yet.")
#         else:
#             for t in tickets:
#                 t.show_ticket()

#     elif option == 5:
#         print("Thank you!")
#         break

#     else:
#         print("Invalid choice!")


# pascal triangle
# num_row=int(input("enter the number of rows:"))
# triangle = []
# for i in range(num_row):
#     row=[1]*(i+1)
#     for j in range(1,i):
#         row[j]=triangle[i-1][j-1]+triangle[i-1][j]
#     triangle.append(row)
# print(triangle)
            
# s=input("Enter the Roman numeral:")
# roman = {
#             'I': 1, 'V': 5, 'X': 10,
#             'L': 50, 'C': 100,
#             'D': 500, 'M': 1000
#         }
# total = 0
# for i in range(len(s)):
#             if i < len(s) - 1 and roman[s[i]] < roman[s[i + 1]]:
#                 total -= roman[s[i]]
#             else:
#                 total += roman[s[i]]
        
# print(total) 
