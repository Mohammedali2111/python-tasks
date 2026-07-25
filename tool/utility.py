def is_even(n):
    return n % 2 == 0

def is_odd(n):
    return n % 2 != 0

# Renamed to avoid overriding built-in functions
def get_max(num):
    return max(num)

def get_min(num):
    return min(num)

def average(num):
    return sum(num)/len(num)

def reverse(s):
    return s[::-1]

def vowels(s):
    vowels_set = "aeiouAEIOU"
    return sum(1 for ch in s if ch in vowels_set)

def palindrome(s):
    return s == s[::-1]

def fahrenheit_to_celsius(f):
    return (f - 32) * 5/9

def celsius_to_fahrenheit(c):
    return (c * 9/5) + 32

def kg_to_pound(kg):
    return kg * 2.20462

def pound_to_kg(lb):
    return lb / 2.20462