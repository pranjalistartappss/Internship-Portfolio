# Basic question 

# Reverse a number
def reverse_number(n):
    rev = 0
    while n>0:
        digit = n % 10
        rev = rev *10 + digit 
        n = n//10
    return rev
print(reverse_number(1234))

# Check palindrome (number & string)
def palindrome_number(n):
    original = n
    rev = 0 
    while n > 0:
        rev = rev*10 + (n%10)
        n = n //10 
    return original == rev

# Count digits in a number
def count(n):
    count = 0
    for i in range(1,n+1):
        count += 1
        n = n//10
    return count 

# Find factorial (iterative + recursive)
def factorial(n):
    fact = 1
    for i in range(1, i+1):
        fact *= i
    return fact

# Fibonacci series
def fibonacci(n):
    a,b = 0,1
    for _ in range(n):
        print(a,  end = " ")
        a,b = b , a+b

# Check prime number
# GCD / LCM of two numbers
# Armstrong number
def armstrong(n):
    original = n 
    rev = 0
    while n > 0: 
        digit = n % 10
        rev = rev * 10 + digit 
        n = n//10
    return original == rev

# Sum of digits
def sum_of_digit(n):
    total = 0 
    while n > 0:
        total  = total + n %10
        n = n //10
    return total

# Swap two numbers without temp
def swap(a,b):
    a = a +b
    b = a -b
    a = a - b
    return a,b


# IF- ELSE QUESTION 

# Find largest of 3 numbers
def largest(a,b,c):
    if a>b & a>c:
        return a
    elif b>a % b>c:
        return b
    else:
        return c
    
# Check even/odd
def even_odd(n):
    if n%2 == 0:
        return "even"
    else:
        return "odd"
# Leap year check
# Grade system (marks input)
def grade(marks):
    if marks >= 80:
        return "A"
    elif marks > 75:
        return "B"
    elif marks >= 50:
        return "C"
    else:
        return "Fail"

# Quadratic equation roots
# Calculator using if-
def calculator(a,b,op):
    if op == '+':
        return a+b
    elif op == '-':
        return a - b
    elif op == '*':
        return a * b
    elif op == '/':
        if b != 0:
            return a / b
        else:
            return "Division by zero error"
    else:
        return "Invalid operator"
    
# Check triangle type
def triangle_type(a,b,c):
    if a == b == c:
        return "Equilateral"
    elif a == b or b == c or a == c:
        return "Isosceles"
    else:
        return "Scalene"
    
# Profit/Loss calculation
def profit_loss(cp, sp):
    if sp > cp:
        return "profit = ",sp-cp
    elif cp > sp:
        return "Loss =", cp - sp
    else:
        return "No Profit No Loss"


#LOOPS

# Print patterns (star, number)
def right_pattern(n):
    for i in range(1,n+1):
        print("*" * i)
right_pattern(5)

# Reverse number using loop
def reverse_number(arr):
    rev = 0 
    while n > 0:
        digit =  n% 10
        rev = rev*10 + digit 
        n = n//10
    return arr

# # Sum of n natural numbers
def sum(n):
    total = 0 
    for i in range(1,n+1):
        total += i
    return total

# Multiplication table
def multiplication(n):
    for i in range(1,11):
        print(f"{n} * {i} = {n*i}")

# Count frequency of digits
# Strong number
# Perfect number

#SORTING ALGORITHM
# BUBBLE SORT
# When array already sorted 
# Best Case → O(n) , normal bubble sort case = n**2

def bubble_sort(arr):
    n = len(arr)
    for i in range(n):
        swapped = False

        for j in range(0,n-i-1):
            if arr[j] > arr[j+1]:
                arr[j],arr[j+1] = arr[j+1],arr[j]
                swapped = True
        if not swapped:
            break
    return(arr)

# selection sort 
# Best Case: O(n²)
# Worst Case: O(n²)
def selection_sort(arr):
    n = len(arr)
    for i in range(n):
        mini_index = i

        for j in range(i+1,n):
            if arr[j] > mini_index:
                mini_index = j
        
        arr[i], arr[mini_index] = arr[mini_index], arr[i]

    return arr

# union of two array 
arr1 = [1, 2, 3, 5, 6, 6, 7]
arr2 = [4, 6, 7, 8, 9, 9, 10, 11, 11]

ans = []
visited = set()

for i in arr1:
    if i not in visited:
        ans.append(i)
        visited.add(i)

for j in arr2:
    if j not in visited:
        ans.append(j)
        visited.add(j)

print(ans)

# two sum 
def longest_subarray(arr,k):
    n = len(arr)
    b = 0 
    f = 0 
    maxi =0
    curr_sum = 0 
    for i in range(n):
        curr_sum += arr[f]
        
        while curr_sum > k:
            curr_sum -= arr[b]
            b += 1
            
        if curr_sum == k:
            maxi = max(maxi,f-b+1)
    return maxi
    
arr = [10, 5, 2, 7, 1, 9]
k = 15
result = longest_subarray(arr,k)
print(result)
        
# sort an array 0,1,2s  using selection sort 

        
