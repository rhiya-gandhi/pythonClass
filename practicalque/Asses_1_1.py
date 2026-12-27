# # Write a program that searches a number in a list and terminates the loop using break
# # once the number is found.
# def search(arr,key):
#     for i in arr:
#         if i == key:
#             print("found")
#             break
#     else:
#         print("not found")
# arr = [10,12,23]
# key =  12
# search(arr,key)

# 2. Write a program that counts the number of digits in a positive integer without
# converting it into a string. For example, input 58321 should produce 5.
# n = int(input("enter a number to count its digits "))
# cnt = 0
# while n > 0:
#     n = n//10
#     cnt += 1
# print(cnt)

# 3. Write a program to display numbers from 51 to 70 excluding multiples of 3 using
# continue

# for i in range (50,71):
#     if i % 3 == 0:
#         continue
#     print(i)

# 4. Create a generator that produces all even numbers between 1 and 30
# def generate():
#     for i in range (1,31):
#         if i % 2 == 0:
#             yield i
# for num in generate():
#     print(num)

# 5. Write a function that accepts any number of arguments and returns a dictionary
# showing the frequency of each value.
# def accept(*args):
#     dict = {}
#     for i in args:
#         if i in dict:
#             dict[i]+=1
#         else:
#             dict[i]=1
#     return dict
# print(accept(10,10,10,20,20,30,30,40))
