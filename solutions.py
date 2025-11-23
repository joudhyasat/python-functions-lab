#Exercises

# 1.Define a function, max_of_two_numbers(), that takes two numbers as arguments and
# returns the largest of them. I would suggest using conditional statements.
# Do a Google search to figure this out if you forgot how conditionals work.

def max_of_two_numbers(a,b):
    if a>b:
        return a
    else:
        return b    

print(max_of_two_numbers(10,30))

# 2.Define a function, max_of_three(), that takes three numbers as arguments
# and returns the largest of them.

def max_of_three(a,b,c):
    if a > b and a > c:
        return a
    elif b > a and b >c:
        return b
    else:
        return c        

print(max_of_three(10,5,3))

# another way to do this 

def max_of_three(a,b,c):
    return max(a,b,c)

print(max_of_three(48,27,56))    

# 3.Write a function, is_character_a_vowel(), that takes a character 
# (i.e., a string of length 1) and returns true if it's a vowel and false otherwise.

def is_character_a_vowel(a):
    if a in 'aouieAOUIE':
        return True
    else:
        return False  

print(is_character_a_vowel('a')) 
print(is_character_a_vowel('b'))     

# 4.Write a function foo() that returns the number (length) of arguments
# passed to it when called.

def foo(*args):
    return len(args)

print(foo(1,2,3,4,5,6,7,8)) 
print(foo('joud','hala','ghala','owen')) 


# 5.Define a function, reverse_string(), that computes the reversal of a string.
# For example, reverse_string("jag testar") should return the string ratset gaj.

def reverse_string(a):
    return a[::-1]

print(reverse_string('jag testar'))    
print(reverse_string('joud Al-Hyasat'))

#Bonus
# 6.Write a function, find_longest_word(), that takes a list of words and returns
# the length of the longest one.

def find_longest_word(*args):
    longest_word=0
    for w in args:
        if len(w) > longest_word:
            longest_word=len(w)
    return longest_word

print(find_longest_word('joud','three','longest'))

# 7.Write a function, filter_long_words(), that takes an list of words and a number,
# i, and returns the word(s) in the list that are longer than i characters.

def filter_long_words(i,*args):
    new_list=[]
    for a in args:
        if len(a) > i:
            new_list.append(a)
    return new_list

print(filter_long_words(5,'phone','python','java','JavaScript'))            
            
# another way

def filter_long_words(i, *args):
    return [word for word in args if len(word) > i]

print(filter_long_words(5,'phone','python','java','JavaScript'))