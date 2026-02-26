# # stack=[]

# # while True:
# #     print("\n1.push\n2.pop\n3.display\n4.exit")
# #     choice=int(input("Enter the choice:"))
# #     if choice == 1:
# #         val = int(input("Enter the Value :"))
# #         stack.append(val)
# #         print("pushed",val)
# #     elif choice == 2:
# #         if not stack:
# #             print("Stack Empty")
# #         else:
# #             print("popped",stack.pop())
# #     elif choice == 3:
# #         if not stack:
# #             print("Stack Empty")
# #         else:
# #             print("Top")
# #     elif choice == 4:
# #         print("stack:",stack)
# #     else:
# #         print("Invalid choice")
# #         break

# #  queue operation
# #  enqueue - add an item at rear


# # queue=[]

# # while True:
# #     print("\n1.enqueue\n2.dequeue\n3.peek\n4.display\n5.exit")
# #     choice=int(input("Enter the choice:"))
# #     if choice == 1:
# #         val = int(input("Enter the Value :"))
# #         queue.append(val)
# #         print("Added",val)
# #     elif choice == 2:
# #         if not queue:
# #             print("Queue Empty")
# #         else:
# #             print("Removed",queue.pop())
# #     elif choice == 3:
# #         if not queue:
# #             print("Queue Empty")
# #         else:
# #             print("Front",queue[0])
# #     elif choice == 4:
# #         print("Queue:",queue)
# #     else:
# #         print("Invalid choice")
# #         break

# #  circular queue
# #  reuse empty spaces
# #  save many

# # n=3
# # queue=[none]*3
# # front = 0
# # rear = 0

# # # import
# # queue[rear]=10
# # rear=[rear+1]%size


        


# # size = 5
# # queue = [None] * size
# # front = -1
# # rear = -1

# # def enqueue(value):
# #     global front, rear
    
# #     if (rear + 1) % size == front:
# #         print("Queue Full")
# #         return
    
# #     if front == -1:
# #         front = 0
    
# #     rear = (rear + 1) % size
# #     queue[rear] = value
# #     print(value, "inserted")

# # def dequeue():
# #     global front, rear
    
# #     if front == -1:
# #         print("Queue Empty")
# #         return
    
# #     removed = queue[front]
    
# #     if front == rear:
# #         front = rear = -1
# #     else:
# #         front = (front + 1) % size
    
# #     print(removed, "removed")

# # def display():
# #     if front == -1:
# #         print("Queue Empty")
# #         return
    
# #     i = front
# #     print("Queue elements:")
    
# #     while True:
# #         print(queue[i], end=" ")
# #         if i == rear:
# #             break
# #         i = (i + 1) % size
# #     print()

# # while True:
# #     print("\n1.Enqueue")
# #     print("2.Dequeue")
# #     print("3.Display")
# #     print("4.Exit")

# #     choice = int(input("Enter choice: "))

# #     if choice == 1:
# #         value = int(input("Enter value: "))
# #         enqueue(value)

# #     elif choice == 2:
# #         dequeue()

# #     elif choice == 3:
# #         display()

# #     elif choice == 4:
# #         break

# #     else:
# #         print("Invalid choice")

# # priority queue
# # remove element based on 

# # ?highest priority remove first
# # not normal fifo
# # smaller number = prority

# # task1
# # task2
# # task3

# # hospital emergency room
# # CPU task scheduling
# # print task priority//
# # network packet routing

# # Normal queue vs priority queue

# # psuedo code

# # insert

# # create emoty priority queue. create empty list
# # insert element with priority

# # insert Heap

# # import heapq
# # pq=[]

# # heapq.heappush(pq,3)
# # heapq.heappush(pq,2)
# # heapq.heappush(pq,1)
# # print("prioroty queue",pq)

# # print("Removed",heapq.heappop(pq))
# # print("Removed",heapq.heappop(pq))
# # print("Removed",heapq.heappop(pq))

# import heapq
# pq=[]

# heapq.heappush(3, "medium task")
# heapq.heappush(2, "high task")
# heapq.heappush(1,"low task")

# while pq:
#     priority,task=heapq.heappop(pq)
#     print(priority,task)

# num=[0,1,2,3,8]
# max_num=max(num)
# missing=[]
# for i in range(max_num+1):
#     if i not in num:
#         missing.append(i)
#         print("missing number:",missing)

