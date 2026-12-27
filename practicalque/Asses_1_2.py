# 1. Write a single list comprehension that generates the squares of all odd numbers from
# 1 through 15.

# result = [i*i for i in range(1,16) if i % 2 != 0]
# print(result)

# 2. Create a generator that produces all odd numbers between 11 and 20.
# def generator():
#     for i in range(11,21):
#         if i % 2 != 0:
#             yield i
# for num in generator():
#     print(num)

# 3. Write a program to display numbers from 1 to 20 excluding multiples of 5 using
# continue

# for i in range(1,21):
#     if i % 5 == 0:
#         continue
#     print(i)

# 5. Write a function that accepts any number of numeric arguments and returns the
# second largest number. Return None if fewer than two numbers are provided.
def accepts(*args):
    if len(args)<2:
        return None
    number = sorted(set(args),reverse=True)
    return (number[1])
print(accepts(1010,10,20,30,70))