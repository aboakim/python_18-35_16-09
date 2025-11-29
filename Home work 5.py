# Xndir 1
#---------------------------------------------
# Gumar = 0  
# Qanak = 0      
# while True:
#     n = int(input('Eneter number:  '))
#     if Qanak == 0 and n == 0: 
#         print('Error')
#         break
#     if n == 0:  
#         if Qanak > 0:
#             Mijin = Gumar / Qanak
#             print('Mijin tvabanakan ', Mijin)
#         break
#     Gumar += n
#     Qanak += 1
# -------------------------------------
# Xndir 2
# -------------------------------------
# Hin_gin = [4.95 , 9.95 , 14.95 , 19.95 , 24.95]
# zexch = (Hin_gin * 60 ) / 100                  
# for i in Hin_gin:                              
#     Zexch = Hin_gin * zexch                    
#     Nor_gin = Hin_gin - Zexch                  
#     print(Hin_gin , Nor_gin)                   
#     break                                      
# ------------------------------------ 
# Xndir 3
# ------------------------------------
# for celsius in range(0,101, 10):
#     fahrenheit = celsius * 9/5 + 32
#     print(fahrenheit)
# -------------------------------------
# Xndir 4
# for i in 'abc':
#     for j in range(1,3):
#         print(i , j)

# coins 25$, 10$, 5$, 1$
# coins count = 8 amount = 67
# if amount = 67 return true


# def can_make_amount(amount, coins, count):
   
#     if amount == 0 and count >= 0:
#         return True    
#     if amount < 0 or count == 0:
#         return False
#     for coin in coins:
#         if can_make_amount(amount - coin, coins, count - 1):
#             return True

#     return False


# coins = [25, 10, 5, 1]
# count = 8
# amount = 67

# print(can_make_amount(amount, coins, count))

# def flatten(lst):
#     result = []
#     for i in lst:
#         if isinstance(i, list):
#             result.extend(flatten(i))  # рекурсия
#         else:
#             result.append(i)
#     return result

# print(flatten(mylist))

# mylist =  [1, [2, 3], [4, [5, [6, 7]]], [[[8], 9], [10]]]

# def flatten(lst):
#     if not lst:
#         return []
#     first, *rest = lst
#     if isinstance(first, list):
#         return flatten(first) + flatten(rest)
#     else:
#         return [first] + flatten(rest)

# print(flatten(mylist))