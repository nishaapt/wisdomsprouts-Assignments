#Write a function is_even(n) that returns "Even" if the number is even, otherwise "Odd".
def is_even(n):
    if n % 2 == 0:
        return "Even"
    else:
        return "Odd"

n = int(input("Enter a number: "))
print(is_even(n))

#Write a function largest(a, b) that returns the larger number.
def largest(a, b):
    if a > b:
        return a
    else:
        return b

a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

print("Largest number:", largest(a, b))

#Write a function print_numbers(n) that prints numbers from 1 to n using a loop.
def print_numbers(n):
    for i in range(1, n + 1):
        print(i)

n = int(input("Enter a number: "))
print_numbers(n)

#Write a function sum_n(n) that returns the sum of numbers from 1 to n.
def sum_n(n):
    total = 0
    for i in range(1, n + 1):
        total = total + i
    return total

n = int(input("Enter a number: "))
print("Sum:", sum_n(n))

#Write a function table(n) that prints the multiplication table of n from 1 to 10.
def table(n):
    for i in range(1, 11):
        print(n, "x", i, "=", n * i)

n = int(input("Enter a number: "))
table(n)

#Write a function that takes a list and returns how many even numbers it contains.
def count_even(numbers):
    count = 0

    for i in numbers:
        if i % 2 == 0:
            count = count + 1

    return count

print(count_even([1, 2, 3, 4, 6]))

#Write a function that prints numbers from 1 to 100.
#If divisible by 3, print "Fizz".
#If divisible by 5, print "Buzz".
#If divisible by both, print "FizzBuzz".

def fizzbuzz():
    for i in range(1, 101):
        if i % 3 == 0 and i % 5 == 0:
            print("FizzBuzz")
        elif i % 3 == 0:
            print("Fizz")
        elif i % 5 == 0:
            print("Buzz")
        else:
            print(i)

fizzbuzz()

#Write a function that returns True if a string is a palindrome.
def palindrome(s):
    if s == s[::-1]:
        return True
    else:
        return False

word = input("Enter a string: ")
print(palindrome(word))

#Write a function that counts the vowels in a string.
def count_vowels(s):
    count = 0

    for ch in s.lower():
        if ch in "aeiou":
            count = count + 1

    return count

word = input("Enter a string: ")
print("Number of vowels:", count_vowels(word))

#Write a function that returns the second largest number in a list without using sort().
def second_largest(numbers):
    largest = float('-inf')
    second = float('-inf')

    for num in numbers:
        if num > largest:
            second = largest
            largest = num
        elif num < largest and num > second:
            second = num

    if second == float('-inf'):
        return "No second largest number"

    return second

numbers = [10, 20, 5, 30, 15]
print("Second largest:", second_largest(numbers))

#Generate a random number between 1 and 10. Keep asking the user to guess until they get it right. Use a loop, conditionals, and functions.
import random

def guessing_game():
    number = random.randint(1, 10)

    while True:
        guess = int(input("Guess a number between 1 and 10: "))

        if guess == number:
            print("Correct! You won.")
            break
        elif guess < number:
            print("Too low! Try again.")
        else:
            print("Too high! Try again.")

guessing_game()

#Write a function grade(marks) that:
# Returns "A" for marks ≥ 90.
# Returns "B" for marks ≥ 80.
# Returns "C" for marks ≥ 70.
# Returns "D" for marks ≥ 60.
# Otherwise returns "F".

def grade(marks):
    if marks >= 90:
        return "A"
    elif marks >= 80:
        return "B"
    elif marks >= 70:
        return "C"
    elif marks >= 60:
        return "D"
    else:
        return "F"

marks = int(input("Enter your marks: "))
print("Your grade is:", grade(marks))

