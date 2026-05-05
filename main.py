# Quote Generator 


# List of 10 quotes as tuples (quote, author)
import random


quotes = [
    ("The only way to do great work is to love what you do.", "Steve Jobs"),
    ("In the end, we will remember not the words of our enemies, but the silence of our friends.", "Martin Luther King Jr."),
    ("The future belongs to those who believe in the beauty of their dreams.", "Eleanor Roosevelt"),
    ("It does not matter how slowly you go as long as you do not stop.", "Confucius"),
    ("Success is not final, failure is not fatal: It is the courage to continue that counts.", "Winston Churchill"),
    ("The only impossible journey is the one you never begin.", "Tony Robbins"),
    ("Life is what happens to you while you're busy making other plans.", "John Lennon"),
    ("The greatest glory in living lies not in never falling, but in rising every time we fall.", "Nelson Mandela"),
    ("Don't let yesterday take up too much of today.", "Will Rogers"),
    ("You are never too old to set another goal or to dream a new dream.", "C.S. Lewis")
]

#display a quote at random
print(f'"{random.choice(quotes)[0]}" --{random.choice(quotes)[1]}')
