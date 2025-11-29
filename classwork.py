# import random

# tarberak = ['tuxt' , 'qar' , 'mkrat' ]
# im_tarberak = input('tuxt , qar , mkrat-------')
# pc_tarberak = random.choice(tarberak)
# Im_Haxtanak = 0
# PC_Haxtanak = 0


# while im_tarberak < 3 and  pc_tarberak < 3:
#      print('Voch voqi')
     

# if(im_tarberak == "qar" and pc_tarberak == "mkrta") or \
#         (im_tarberak == "tuxt" and pc_tarberak == "qar") or \
#         (im_tarberak == "mkrta" and pc_tarberak == "tuxt"):
        
#         print("You win! (You have 1 point)")
        

# else:
#         print('PC is win')
#         hashiv += 1

# while True:
#     while True:
#         if hashiv == 3:
#          break
#         else:
#          print(hashiv)
#         hashiv += 1
#         break
                             
# tiv = int(input('Tiv = ')) 
# n = 1
# while True:
#     if (tiv * 1 ) % n == 0 :
#         print('tiv@ parz che') 
#         n += 1
#         break      
#     else:
#         print('Ti@ parz e')
#         break
# n = int(input('Enter size:  '))
# count = 0
# while True:
#     if n <= 12:
#         break
#     else:
#         n /= 2
#         count += 1
# print(count * 2)        

# text = input('Enter text:  ')
# for i in range(0, len(text) + 1):
# #     print(text[:i])
# # for i in range(len(text) - 1, 0 -1):
# #  print(text[:i])

# for i in range(1 , 11):
#     for j in range(1, 11):
#         print(f'{i * j :> 2}', end='')
#     print()

# text = 'python 3,14'    
# tar = 0
# synvol = 0
# tiv = 0
# for i in text:
#     if i.isdigit():
#         tiv += 1
#     elif i.isalpha():
#         tar += 1
#     else:
#         synvol += 1
# print(tiv, tar, synvol)          
# a = int(input('Enter A: '))
# b = int (input('Enter B: '))
# for i in range(1, a * b + 1):
#     if i % a == 0 and i % b == 0:
#      print(i)
#      break
# number = 0
# count = 0
# gumar = 0
# a = 1
# b = 2
# for i in range(1,20):
#     if i % b != 0:
#         count += 1
#         number += i
#         gumar = number / count
# print(gumar)

# number = int(input('Enter number: '))
# summ = 0
# for i in str(number):
#     summ += int(i)
# print(summ)
# age = input('Age: ')
# summ = 0
# while True:
#     age = input('Age: ')
#     if age == '':
#      break
#     else:
#        age = int(age)
#        if age <= 2:
#           continue
#        elif 3 <= age <= 12:
#           summ += 14
#        elif 13 <= age <= 65:
#           summ += 23
#        else:
#           summ += 12
# print(summ)         
# pi = 3
# a, b, c = 2, 3, 4
# for i in range(0, 15):
#     pi += (4 / (a * b * c)) * (-1) ** i
#     a, b, c = a + 2, b + 2, c + 2
# print(pi)


# for i in range(0,6):
#     for j in range(i, 10 + i + 1, 2):
#         print(f'{j :> 4}', end = '')
# #     print()    

# a = int(input('Enter number: '))
# for i in range(1 , a + 1):
#     for j in range(i):
#         print(i, end = '')
#     print()    

# a = int(input('Enter tox:'))
# b = int(input('Enter syun: '))
# for i in range(0 , a ):
#     for j in range(0, b):
#         if j == 0 or j == b - 1:
#             print('|', end = ' ')
#         elif i == 0 or i == a - 1:
#             print('-', end = ' ')
#         else:
#             print(' ',end = ' ')
#      print()  
      
# n = int(input("input N: "))
# for i in range(0 , n + 1):
#     for j in range(0 , n + 1):
#      if i == j or i + j == n:
#         print('^', end = ' ')
#      else:
#         print(' ', end = ' ')
#     print()

# n = int(input('Enter N: '))
# for i in range (1 , n + 1 ):
#     for j in range(1 , 2 * n):
#         if n >= i + j or j - i > n - 1:
#          print(' ', end = '')
#         else:
#          print('#', end = '')  
#     print()            
  

# tiv = int(input('Enter tiv: '))
# for i in range(1 , tiv + 1):
#     for j in range(1 , i ,):
#         print(j, end = '')
#     print()


# n = int(input('Enter tiv = '))
# for i in range(1 , n + 1):
#     for j in range(1 , i):
#         i + j <= 4
#         n += 2
#         print(j, end = ' ')
#         else:
#          print(' ', end = ' ')
#         print()    


# n = int(input('Enter number:  '))
# for i in range(0 , n, -1):
#     for j in range(i):
#         print(j)

# for i in range(0, 6):
#     for j in range(0 , i, -1):
        
# n = int(input('Enter number: '))
# summ = 0
# for i in range(1, n + 1 ):
#     factorial = 1
#     for j in range(1, i + 1):
#         factorial *= 1
#         summ += factorial
# print(factorial)  
# n = int(input("enter num: "))
# for i in range(1, n + 1):
#     k = 0
#     for j in range(1, n + 1):
#         if j <= i:
#             print(n - k, end ='')
#             k += 1
#         else:
#             print('.', end = '')
#     k = 0
#     if j <= i:
#      print(n - k, end ='')
#      k -= 1
#     else:    
#      print('.', end='')
#     print()            

# import msvcrt
# import random

# print('W|A|D|S====>')
# x = msvcrt.getwche()

# a = int(input('Enter A: '))
# b = int(input('Enter B: '))

# kapik = random.randint(1, a - 2)
# kapik2 =  random.randint(1, b - 2)

# banana = random.randint(1, a - 2)
# banana2 = random.randint(1, b - 2)

# while True:
#     x = msvcrt.getwche().lower
#     if x == 'a':
#         kapik2 -= 1
#     elif x == 'd':
#         kapik2 += 1
#     elif x == 'w':
#         kapik2 -= 1
#     elif x == 's':
#         kapik2 += 1
    

# for i in range(0, a):
#     for j in range(0, b):
#         if j == 0 or j == b - 1:
#             print('|',end = '')

#         elif i == 0 or i == a - 1:
#             print('. ', end = '')
        
#         elif i == kapik and j == kapik2:
#             print('🐵', end = '')

#         elif i == banana and j == banana2 and i != banana and j != banana2:
#              print('🍌', end = '')

#         else:
#           print('.', end = ' ')

#     print()      

# import msvcrt
# import random
# import os

# a = int(input("enter a: "))
# b = int(input("enter b: "))
# monkeyI = random.randint(1, a - 2)
# monkeyJ = random.randint(1, b - 2)
# bananaI = random.randint(1, a - 2)
# bananaJ = random.randint(1, b - 2)

# while True:
#     x = msvcrt.getwche().lower()
#     if x == "a":
#         monkeyJ -= 1
#     elif x == "d":
#         monkeyJ += 1
#     elif x == "w":
#         monkeyI -= 1
#     elif x == "s":
#         monkeyI += 1
#     else:
#         break
#     os.system('cls')
#     for i in range(0, a):
#         for j in range(0, b):
#             if j == 0 or j == b - 1:
#                 print("|", end=" ")
#             elif i == 0 or i == a - 1:
#                 print("-", end=" ")
#             elif i == monkeyI and j == monkeyJ:
#                 print("🐒", end="")
#             elif i == bananaI and j == bananaJ:
#                 print("🍌", end="")
#             else:
#                 print(".", end=" ")
#         print()


# x = [7, 4, 4, 2, 3, 6]
# art = 1
# for i in x:
#     art *= i
# print(art)

# mylist = [2, 2, 4, 8, 6, 10, 4, 1, 5, 7, 9, 3, 2, 4, 10]
# newlist = []
# for i in mylist:
#      if i % 2 == 0:
#       mylist.remove(i)
#       mylist.extend(newlist)
#      print(newlist)

# mylist = ['hello', 'python', 'bets', 'programming', 'best', 'hi', 'very best', 'team']
# mylist.sort(key=len)
# # print(f'{mylist.sort(key=len)}')
# print(len(mylist[0] + mylist[-1]))

# mylist = [7, 4, 7, 4, 6, 1, 1, 3, 9, 5, 5, 2, 6]
# for i in mylist:
#     if mylist.count(i) == 1:
#      print(i)

# words = []
# while True:
#     word = input('Enter word ')
#     if word == "":
#      break
#     words.append(word)
#     for i in words:
#        if words.count(i) > 1:
#           words.remove(i)
# for i in words:
#    print(i)

# for i in range(1, 10001):
#     for j in range(1, i // 2 + 1):
#         if 

# n = 10000
# for a in range(1, 10000):
#     for i in range(1, a // 2 + 1):
#      while i < a:
#       if a % i == 0:
#         a += 1
#         i += 1
# if a == n:
#     print('kataryal', a)
# else:
#     print('kataryal')

# -----------------------------------------------

# mylist = [7, 4, 10, -6, 3, 2, 5, 9]
# for i in range(len(mylist)):
#     for j in range(len(mylist) - 1):
#      if mylist[j] > mylist[j + 1]:
#         mylist[j], mylist[j + 1] = mylist[j + 1], mylist[j]
# print(mylist)
# ---------------------------

# mylist = [150, -1, 170, 160, -1, -1, -1, 190, 180]
# for i in range(len(mylist)): 
#     for j in range(len(mylist) - 1): 
#      if mylist[j] > mylist[j + 1] and mylist[j] != mylist[j + 1] != -1:
#        mylist[j], mylist[j + 1] = mylist[j + 1], mylist[j]
# print(mylist)
# mylist2 = []
# mylist.append(mylist2)
# for i in range(len(mylist2)):
#     for j in range(len(mylist2) - 1): 

# mylist = [1, 10, 45, 125, 300, 480, 553, 1026]
# while True:
#     n = int(input())
#     if n >= len(mylist) / 2:
#      continue
#     elif n >= mylist / 2:
#        n >= (mylist / 2) / 2
#     else:
#         print(n)

# mylist = ['flower', 'flow', 'flight']
# for i in range(len(mylist) + 1):
#     tar = mylist[0][i]
    
# def test(mylist, n, start, stop):
#     mid = (start + stop) // 2
#     if n == mylist[mid]:
#         return mid
#     elif  n < mylist[mid]:
#       return test(mylist, n, start, mid - 1)
#     else:
#        return test(mylist, n, mid + 1, stop)
# mylist = [1, 2, 3, 40, 45, 53, 75, 79, 90]
# n = int(input('Enter number:---->'))
# start = 0
# stop = len(mylist)
# print(test(mylist, n, start, stop))
    
# mylist = [10, 73, 43, 15, 25, -4, 27]
# for i in range(0, len(mylist) - 1):
#     for j in range(0, len(mylist) - i - 1):
#         if mylist[j] > mylist[j + 1]:
#             mylist[j], mylist[j + 1] = mylist[j + 1], mylist[j]
# print(mylist)


# MORSE_CODE_DICT = {
#     'A': '.-', 'B': '-...', 'C': '-.-.', 'D': '-..',
#     'E': '.', 'F': '..-.', 'G': '--.', 'H': '....',
#     'I': '..', 'J': '.---', 'K': '-.-', 'L': '.-..',
#     'M': '--', 'N': '-.', 'O': '---', 'P': '.--.',
#     'Q': '--.-', 'R': '.-.', 'S': '...', 'T': '-',
#     'U': '..-', 'V': '...-', 'W': '.--', 'X': '-..-',
#     'Y': '-.--', 'Z': '--..',
#     '0': '-----', '1': '.----', '2': '..---', '3': '...--',
#     '4': '....-', '5': '.....', '6': '-....', '7': '--...',
#     '8': '---..', '9': '----.',
#     '.': '.-.-.-', ',': '--..--', '?': '..--..', "'": '.----.',
#     '!': '-.-.--', '/': '-..-.', '(': '-.--.', ')': '-.--.-',
#     '&': '.-...', ':': '---...', ';': '-.-.-.', '=': '-...-',
#     '+': '.-.-.', '-': '-....-', '_': '..--.-', '"': '.-..-.',
#     '$': '...-..-', '@': '.--.-.', ' ': '/'
# }
# def text_to_morse(text):
#     text = text.upper()
#     morse = ''
#     for char in text:
#         if char in MORSE_CODE_DICT:
#             morse += MORSE_CODE_DICT[char] + ' '
#         else:
#             morse += '? ' 
#     return morse.strip()
# text = input("Enter text to convert to Morse code: ")
# morse_code = text_to_morse(text)
# print("Morse code:", morse_code)

# text = input('Enter word: ')
# unique_chars = set(text)
# print('Synvol count', len(unique_chars))

# text = input('Enter word: ')
# print(len({i:'' for i in text}))

# data = {
# 'a': 2,
# 'b': 2,
# 'c': 2,
# 'd': 3,
# 'e': 3,
# 'f': 4
# }
# result = {}
# for key, value in data.items():
#     result.setdefault(value, []).append(key)
# print(result)

# tiv = int(input('Tiv = ')) 
# for i in range(2, tiv // 2 + 1 ):
#     if tiv  % i == 0 :
#         print('tiv@ parz che') 
#         break      
# else:
#     print('Ti@ parz e')
    

# mylist = [4,4,7,1,2,1,7,5,9,9,6,4]
# for i in mylist:
#     if mylist.count(i) == 1:
#         print(i)
# mylist.sort()
# for i in range(0, len(mylist) - 1):
#     if mylist[i] < mylist[i + 1] and mylist[i] > mylist[i - 1] :
#      print(mylist[i])

# dict = {
#     'a': '[]()',
#     'b': '{{}}[]',
#     'c': ')()',
#     'd': '[)'
# }

# text = '(){[]}'
# for synvol in text:
#     if synvol == '(){[]}':
#         print('True')
#     else:
#         print('false')


# text = [3,2,0,1,2]

# for i in text:
#     for j in range(0, i - 1):
#         i = j
#         if j == len(text) - 1:
#             print('True')
#     else:
#      print('False')

# for i in range(len(list1) - len(list2) + 1):
#     match = True
#     for j in range(len(list2)):
#         if list1[i + j] != list2[j]:
#             match = False
#             break
#     if match:
#         is_sublist = True
#         break

# for i in range(11,100):
#     if (i % 10) * (i // 10) * 3 == i:
#         print(i)

# text = str(input('Enter text: '))
# text = text.split
# print(len(text - 1))

# dict = {

#     'I': 1,
#     'V': 5,
#     'X': 10,
#     'L': 50,
#     'C': 100,
#     'D': 500,
#     'M': 1000

# }
# text = str(input('Enter number in Rome: '))
# num = 0
# for i in text:
#     if dict[i] < dict[i]:
#         num += dict[i]
#         print(num - 1)
#     else:

#      num += dict[i]
# print(num)    

# roman_numeral = str(input('Enter rome number: ')) 
# roman_map = {
#     'I': 1, 'V': 5, 'X': 10, 'L': 50,
#     'C': 100, 'D': 500, 'M': 1000
# }

# integer_value = 0
# i = 0
# while i < len(roman_numeral):
#     current_char = roman_numeral[i]
#     current_value = roman_map[current_char]

#     if i + 1 < len(roman_numeral):
#         next_char = roman_numeral[i+1]
#         next_value = roman_map[next_char]

#         if current_value < next_value:
#             integer_value += (next_value - current_value)
#             i += 2  
#             continue

#     integer_value += current_value
#     i += 1

# print(f"The integer value of {roman_numeral} is: {integer_value}")

# def romanMap():
#     map=(("M",  1000),("CM", 900),("D",  500),("CD", 400),("C",  100),("XC", 90),("L",  50),("XL", 40),("X",  10),("IX", 9),("V",  5),("V", 4),("I",  1))
#     return map

# firstNum=ns([0])
# secondNum=ns([1])
# def main():
#     ns=str(input("Enter a roman numeral"))
#     total=0
#     result=0
#     while ns:
#         firstNum=(romanMap(ns[0]))
#         secondNum=(romanMap(ns[1])) 
#         if firstNum is len(ns)>1 or secondNum-1:
#                         total=total+firstNum
#         ns=ns[1:]
#     else:
#         total=total+ns[1]-ns[0]
#         ns=ns[2:]
#         print (total)
# main()

# def taxi(km):
#     return round((km * 1000 / 140) * 0.24 + 4)
# print(taxi(9))

# def xanut(apranq):
#     n = int(input('Enter count: '))
#     return(10.95 + (2.95 * n))
# print(xanut(3))

# def is_Prime(num):
#     for i in range(2, int(num ** 0.5) + 1):
#         if num <= 2:
#             return False
#         if num % i == 0:
#             return False
#     return True
# def next_Prime():
#     num = is_Prime(7)
#     next_num = 1
#     is_Prime(next_num)
#     while not is_Prime(next_num):
#         next_num = next_num + 1
#         return next_num
#     return None


# print(is_Prime(11))
# print(next_Prime())

# def prime_list(mylist):
#     if mylist == []:
#         return []
#     elif mylist[0] % 2 == 0:
#         return prime_list(mylist[1:])
#     else:
#         return [mylist[0]] + prime_list(mylist[1:])
# print(prime_list([7,4,1,2,6,5]))

# def prime_list(mylist):
#     if mylist == []:
#      return 0
#     else:
#        return mylist[0] + prime_list(mylist[1:]) 
# print(prime_list([5,4,6]))

# def decode(mylist):
#     if mylist == []:
#         return []
#     else:
#         return [mylist[0]] * mylist[1] + decode(mylist[2:])
#         # return [mylist[0] * mylist[1] + mylist[2] * mylist[3] + mylist[4] * mylist[5] + mylist[6] * mylist[7]]
# print(decode(["A", 12, "B", 4, "A", 6, "B", 1]))

# def dec_to_binary(n):
#     if n == 0:
#         return ''
#     else:
#      return dec_to_binary(n // 2) + str(n % 2)
# print(dec_to_binary(18))


# def kopekneri_qanak(gumar,kopekner,qanak):
    
#     if gumar == 0 and qanak >= 0:
#         return True
#     if gumar < 0 and qanak == 0:
#         return False
#     for kopek in kopekner:
#        if kopekneri_qanak(gumar - kopek, kopekner, qanak - 1):
#            return True

# kopekner = [25, 10, 5, 1]
# gumar = 67
# qanak = 8
# print(kopekneri_qanak(gumar,kopekner,qanak))

# mylist =  [1, [2, 3], [4, [5, [6, 7]]], [[[8], 9], [10]]]

# print [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
# def find_name(text):

#     dict ={
#         'A' : 'Alpha', 'J': 'Juliet', 'S' : 'Sierra',
#         'B': 'Bravo', 'K': 'Kilo', 'T': 'Tango',
#         'C': 'Charlie', 'L': 'Lima', 'U': 'Uniform',
#         'D': 'Delta', 'M': 'Mike', 'V': 'Victor',
#         'E' :'Echo', 'N' : 'November', 'W': 'Whiskey',
#         'F' :'Foxtrot' ,'O' :'Oscar', 'X' :'Xray',
#         'G' :'Golf', 'P': 'Papa', 'Y': 'Yankee',
#         'H':'Hotel', 'Q': 'Quebec', 'Z': 'Zulu',
#         'I': 'India', 'R':'Rome'
#         }
# name = str(input('Enter name: '))
# def anun(name):
#     for i in name:
#         if i == dict:
# #             print()
# # print(anun(dict))

# def cat(file1,file2):
#     file1 = open("users.txt")
#     print(file1.read())
#     try:
#         with open(file1, mode='r', encoding='utf-8') as file:
#             text = file.read()
#             return text
#     with open('users.txt', mode='a') as file:
#      file2.write('user.txt')
#     print(file2.read())
# print(cat('users.txt', 'new_users.txt'))

# with open('users.txt', 'r', encoding='utf-8') as file:
#       text = file.read().replace('\n', ' ')
# text = text.split(' ')
# text.sort(key = len)
# for i in range():
#        if [i] >= 2 :
#         print(text(i))





# def solution(text, ending):
#     text1 = str(input("Enter text: "))
#     text2 = str(input("Enter 2nd text:"))
#     if text2.append(text1):
#         print(True)
#     else:
#         print(False)

# def find_outlier(integers):
#         list1 = [2, 4, 0, 100, 4, 11, 2602, 36] 
# for i in list1:
#         if i % 2 != 0:
#             print(i, "the only odd number")
# list2 = [160, 3, 1719, 19, 11, 13, -21]
# for j in list2:
#         if j % 2 == 0:
#             print(j, "the only even number")
# #     return None

# def pig_it(text):
#     words = text.split()
#     result = []
#     for w in words:
#         if w.isalpha():  
#             result.append(w[1:] + w[0] + "ay")
#         else:  
#             result.append(w)
#     return " ".join(result)
# print(pig_it('Pig latin is cool'))  
# print(pig_it('Hello world !')) 

# def is_prime(n):
#     if n <= 1:
#         return False
#     if n <= 3:
#         return True
#     if n % 2 == 0 or n % 3 == 0:
#         return False
#     i = 5
#     while i * i <= n:
#         if n % i == 0 or n % (i + 2) == 0:
#             return False
#         i += 6
#     return True
# print(is_prime(1))   
# print(is_prime(2))   
# print(is_prime(-1))

# def sort_array(source_array):
#     odds = sorted([x for x in source_array if x % 2 != 0])
#     result = []
#     odd_index = 0

#     for num in source_array:
#         if num % 2 != 0:
#             result.append(odds[odd_index])
#             odd_index += 1
#         else:
#             result.append(num)
#     return result
# print(sort_array([7, 1]))                     
# print(sort_array([5, 8, 6, 3, 4]))           
# print(sort_array([9, 8, 7, 6, 5, 4, 3, 2, 1, 0])) 

# def recover_secret(triplets):
#     letters = set(''.join([''.join(t) for t in triplets]))
#     result = ''
#     while letters:
#         for letter in letters:
#             if not any(letter in triplet[1:] for triplet in triplets):
#                 result += letter
#                 letters.remove(letter)
#                 triplets = [t.replace(letter, '') for t in [''.join(trip) for trip in triplets]]
#                 triplets = [tuple(filter(None, t)) for t in triplets if any(t)]
#                 break
#     return result
# if __name__ == "__main__":
#     triplets = [
#         ('t','u','p'),
#         ('w','h','i'),
#         ('t','s','u'),
#         ('a','t','s'),
#         ('h','a','p'),
#         ('t','i','s'),
#         ('w','h','s')
#     ]
#     print(recover_secret(triplets))


# def max_tiv(nums):
#     max_sum = float('-inf')
#     current_sum = 0
#     start = end = s = 0
    
#     for i, n in enumerate(nums):
#         if current_sum <= 0:
#             current_sum = n
#             s = i
#         else:
#             current_sum += n
        
#         if current_sum > max_sum:
#             max_sum = current_sum
#             start, end = s, i
    
#     return max_sum, nums[start:end+1]

# nums = [-2, 1, -3, 4, -1, 2, 1, -5, 4]
# print(max_tiv(nums))  


# class uxankyun:
#     def __init__(self,erk,layn):
#         self.erk = erk
#         self.layn = layn
        
#     def S(self):
#         return self.erk * self.layn

# p1 = uxankyun(2,4)
# # print(p1.S())

# class change:
#     def __init__(self,a,b):
#         self.a = a
#         self.b = b


#     def dolar(self):
#         return self.a // self.b 
#     def euro(self):
#         return self.a // self.b 
#     def rub(self):
#         return self.a // self.b

# rub = change(1000, 4)
# dolar = change(1000, 382)
# euro = change(1000, 430)

# print(rub.rub())
# print(dolar.dolar(),'$')
# print(euro.euro())

# class BankAccount:
#     def deposit(self, amount):
#      self.balance = 0
#      self.balance += amount
#      self.transactions.append(f"Deposit: +${amount}")

#     def withdraw(self, amount):
#         if amount > self.balance:
#             return False
#         else:
#             self.balance -= amount
#             self.transactions.append(f"Withdrawal: -${amount}")

#     def trnasfer(self,other_account, amount):
#        if amount > self.balance:
#             return False
#        else:
#             self.balance -= amount
#             other_account.balance += amount
#             self.transactions.append(f"Transfer to {other_account.account_number}: -${amount}")

#     def get_balanc(self):
#         return self.balance
    
#     def clear_transactions(self):
#         self.transactions.clear()


# class TriangalChecker:
#     def __init__(self,a,b,c):
#         self.a = a 
#         self.b = b
#         self.c = c

#     def erankyuni1(self):
#         if (self.a + self.b) <= self.c:
#             print('Erankyuni chi')
#         else:
#             print('Erankyuni')

#     def erankyuni2(self):
#         if self.a + self.b == self.c:
#             print('Erankyuni chi')
#         else:
#             print('erankyuni e')
#     def erankyuni3(self):
#         if self.a <= 0 or self.b <= 0 or self.c <= 0:
#             print('Erankyuni chi')
#         else:
#           print('ok')

# erankyuni1 = (2,5,8)
# erankyuni2 = (3,4,5)
# erankyuni3 = (3,0,6)

# print(erankyuni1.erankyuni1())
# print(erankyuni2.erankyuni2())
# print(erankyuni3.erankyuni3())

# import random
# class zinvor:
#     def __init__(self,name,life):
#         self.name = name
#         self.life = life

# zivor = [
#     zinvor('Vardan Mamikonyan',[100]),
#     zinvor('Vasak davachan',[100])
# ]
# im_tarberak = input('Vardan Mamikonyan' )
# pc_tarberak = random.choice('Vasak davachan' )

# if im_tarberak == pc_tarberak:
#     print('Voch voqi')

# elif(im_tarberak == "krak" and pc_tarberak == "kpnel"):
#     print("Vardan Mamikonyan (Vasak davachan -20)")
# else:
#     print('Vasak davachan')


# import math
# class Shrjan:
#     def __init__(self, X, Y, R):
#         self.X = X
#         self.Y = Y
#         self.R = R

#     def makeres(self):
#         return math.pi * self.R ** 2

#     def erkarutyun(self):
#         return 2 * math.pi * self.R
    
#     def k(self):
#         return 7 * 2 * math.pi * self.R
    
#     def hatvume(self, other):
#         heravorutyun = math.sqrt((self.X - other.X) ** 2 + (self.Y - other.Y) ** 2)
#         return abs(self.R - other.R) <= heravorutyun <= (self.R + other.R)

# shrjan1 = Shrjan(0, 0, 1)
# shrjan2 = Shrjan(0, 5, 1)

# if shrjan1.hatvume(shrjan2):
#     print("Hatvum en")
# else:
#     print("Chen hatvum")

# print("Erkarutyun:", shrjan1.erkarutyun())
# print("K angam mec:", shrjan1.k())
# print("Aragini makeres:", shrjan1.makeres())
# print("Erkrordi makeres:", shrjan2.makeres())

# class student:
    
#     def __init__(self,anun, xumb, gnahatakan):
#         self.anun = anun
#         self.xumb = xumb
#         self.gnahatakan = gnahatakan

#     def mijin(self):
#      return sum(self.gnahatakan) / len(self.gnahatakan)
    
#     def __repr__(self):
#         return f"{self.anun}: {self.mijin():.2f} miavor"


# student = [
#     student('Artyom',[5],[10, 10, 10]),
#     student('Seroj', [5],[9, 10, 10]),
#     student('Harut', [5],[7, 8, 8]),
#     student('Karen', [5],[2, 3, 3]),
#     student('Arsen', [5],[5, 5, 4]),
#     student('Manvel',[5],[9, 8, 8]),
# ]

# sorted_students = sorted(student, key=lambda s: s.mijin(), reverse=True)

# for i in sorted_students:
#     print(f"{s.anun} ({self.xumb}-rd xumb) — mijin gnahatakan{s.mijin():.2f}")
# else:
#    print('')

# import math
# class Covid:
 
#     def __init__(self,mard,jermastichan):
#         self.mard = mard
#         self.jermastichan = jermastichan

#     def stugum(self):
#         return 120 <= self.jermastichan * math.pi >= 128
    
# import random

# class Home:
    
#     money = 100
#     food = 50
#     food_for_cat = 30
#     dirty = 0

# class Human:
    
#     def __init__(self, name):

#         self.name = name
#         self.hungry = 30
#         self.happy = 100

#     def eat(self, count):

#         self.hungry += count
#         Home.food -= count

#     def like_cat(self):

#         self.happy += 5
#         self.hungry -= 10

# class Husband(Human):
    
#     def play(self):

#         self.hungry -= 10
#         self.happy += 20

#     def work(self):

#         self.hungry -= 10
#         Home.money += 150

# class Wife(Human):
    
#     def buy_products(self, count, cat_count):

#         Home.money -= count
#         Home.money -= cat_count
#         self.hungry -= 10

#     def buy_shub(self):

#         Home.money -= 350
#         self.hungry -= 10
#         self.happy += 60

#     def clean(self, count):
#         Home.dirty -= count
#         self.hungry -= 10

# class Animal:
    
#     def __init__(self, name):
#         self.name = name
#         self.hungry = 30

#     def eat(self, count):

#         self.hungry += count * 2

#     def sleep(self):

#         self.hungry -= 10

# class Cat(Animal):
    
#     def pokel_aboyner(self):
#         self.hungry -= 10
#         Home.dirty += 5

# h1 = Husband('Mamikon')
# w1 = Wife('Qrist')
# c1 = Cat('Murzik')
# Husband_methods = ['eat', 'play', 'work', 'like_cat']
# Wife_methods = ['eat', 'buy_products', 'buy_shub', 'clean', 'like_cat']
# Cat_methods = ['eat', 'sleep', 'pokel_aboyner']

# for i in range(365):
    
#     h = random.choice(Husband_methods)
#     w = random.choice(Wife_methods)
#     c = random.choice(Cat_methods)

#     print(f'----------- Day {i} ---------------')
#     print(f'Home\n\tmoney {Home.money}, food {Home.food}, food for cat {Home.food_for_cat}, Dirty {Home.dirty}')
#     print(f'Human\n\thungry {h1.hungry}, happy {h1.happy}')
#     print(f'Wife\n\thungry {w1.hungry}, happy {w1.happy}')
#     print(f'Cat\n\thungry {c1.hungry}')

#     if h == 'eat':
#         h1.eat(random.randint(1, 30))
#     elif h == 'play':
#         h1.play()
#     elif h == 'work':
#         h1.work()
#     elif h == 'like_cat':
#         h1.like_cat()

# class BankAccount:

#     def __init__(self, account_number, balance=0):
#         self.__account_number = account_number
#         self.__balance = balance
#         self.transactions = []

#     def deposit(self, amount):
#         self.__balance += amount
#         self.transactions.append(f'Deposit: +${amount}')

#     def withdraw(self, amout):
#         if self.__balance >= amout:
#             self.__balance -= amout
#             self.transactions.append(f'Withdraw: -${amout}')
#         else:
#             print('No Money')

#     def transfer(self, other_account, amount):
#         if self.__balance >= amount:
#             self.__balance -= amount
#             self.transactions.append(f'Transfer to {other_account.__account_number}: -${amount}')
#             other_account.__balance += amount
#             other_account.transactions.append(f'Transfer from {self.__account_number}: +${amount}')
#         else:
#             print('No Money')

#     def generate_statement(self):
#         print(f'Balance = {self.__balance}\nHistory = {self.transactions}')
    
#     def get_balance(self):
#         print(self.__balance)

#     def clear_transactions(self):
#         self.transactions.clear()

# Vardan_Mamikonyan = BankAccount('9051 1802 0906 2206', 77777)
# Vasak_davachan = BankAccount('4375 1110 1048 3620', 0)
# Vardan_Mamikonyan.deposit(1000)
# Vardan_Mamikonyan.deposit(1000)
# Vardan_Mamikonyan.withdraw(350)
# Vasak_davachan.deposit(50)
# Vasak_davachan.deposit(5)
# Vasak_davachan.deposit(7)
# Vardan_Mamikonyan.transfer(Vasak_davachan, 1500)
# Vardan_Mamikonyan.generate_statement()
# Vasak_davachan.generate_statement()


# class PaginationHelper:
    
#     def __init__(self, collection, items_per_page):
#         self.collection = collection
#         self.items_per_page = items_per_page
    
#     def item_count(self):
#         return len(self.collection)
    
#     def page_count(self):
#         if self.item_count() == 0:
#             return 0
#         return (self.item_count() + self.items_per_page - 1) // self.items_per_page

#     def page_item_count(self, page_index):
#          if page_index < 0 or page_index >= self.page_count():
#             return -1

#          if page_index < self.page_count() - 1:
#             return self.items_per_page

        
#          return self.item_count() - (self.items_per_page * (self.page_count() - 1))
    
#     def page_index(self, item_index):
#          if item_index < 0 or item_index >= self.item_count():
#             return -1
#          return item_index // self.items_per_page
    
# helper = PaginationHelper(['a','b','c','d','e','f'], 4)

# print(helper.page_count())        
# print(helper.item_count())        
# print(helper.page_item_count(0)) 
# print(helper.page_item_count(1))  
# print(helper.page_item_count(2))  

# print(helper.page_index(5))       
# print(helper.page_index(2))       
# print(helper.page_index(20))      
# print(helper.page_index(-10))   

# import time

# def timer(func):
#     def wraps_func(*args, **kwargs):
#         time.sleep = 4
#         st = time.time()
#         func(*args, **kwargs)
#         et = time.time()
#         return et - st
#     return wraps_func

# # @timer
# # def timer(*args, **kwarg):
# #     time.sleep = 4
# #     return number_s

# @timer
# def number_s():
#     return [i ** 3 for i in range(1000000)]

# print(number_s())

# def element(func):
#     def wrapper(*args):
#         result = []


# def summ(a, b):
#     return a + b
# print(sum([2, 3], [5, 5], [7, 6], [1, 3]))
# [5, 10, 13, 4]

# from selenium import webdriver
# from selenium.webdriver.common.by import By
# import time
# driver = webdriver.Chrome()
# driver.maximize_window()
# try:
#     driver.get(url = 'https://www.list.am/am/')
#     time.sleep(1)
#     driver.find_element(By.XPATH,"//div/a[@href='/am/category/16']").click()
#     time.sleep(1)
#     driver.find_element(By.XPATH,"//div/a[@original-title='Մարդատար ավտոմեքենաներ']").click()
#     time.sleep(1)
#     driver.find_element(By.XPATH,"//div/a[normalize-space(text())='Մարդատար ավտոմեքենաներ']").click()
#     time.sleep(1)
#     driver.find_element(By.CSS_SELECTOR,"#ff > div:nth-child(5) > div > div.co5 > div.me > img").click()
#     time.sleep(1)
#     driver.find_element(By.XPATH,"//div[@data-name='BMW']").click()
#     time.sleep(10)

# except Exception as ex:
#     print(ex.__class__.__name__)
# finally:
#     driver.close()
#     driver.quit()

# text = 'barikplekoabzippjokllau'
# vowels = 'aeiou'

# found = [ch for ch in text if ch in vowels]

# def is_vowel_order_ok(v_list):
#     for i in range(1, len(v_list)):
#         if v_list[i] < v_list[i - 1]:  
#             return False
#     return True

# print(found)
# print(is_vowel_order_ok(found))

# def meeting_slots(slot1, slot2, duration):
#     i = 0
#     j = 0

#     while i < len(slot1) and j < len(slot2):
#         start = max(slot1[i][0], slot2[j][0])
#         end = min(slot1[i][1], slot2[j][1])

#         if end - start >= duration:
#             return [start, start + duration]

#         if slot1[i][1] < slot2[j][1]:
#             i += 1
#         else:
#             j += 1

#     return []

# slot1 = [[5, 17], [20, 27], [45, 60], [82, 93]]
# slot2 = [[1, 12], [22, 30], [35, 47], [52, 81], [83, 88], [92, 100]]
# duration = 8

# print(meeting_slots(slot1, slot2, duration))

class Solution(object):
    def maxSubarraySum(self, nums, k):
        n = len(nums)

        prefix = [0] * n
        prefix[0] = nums[0]
        for i in range(1, n):
            prefix[i] = prefix[i - 1] + nums[i]

        ans = -10**30  
        for start in range(k):
            sum_ = 0
            i = start
            while i + k <= n:
                curr = prefix[i + k - 1] - (prefix[i - 1] if i != 0 else 0)
                sum_ = max(curr, sum_ + curr)  
                ans = max(ans, sum_)
                i += k

        return ans