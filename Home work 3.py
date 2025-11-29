# Xndir 1
# ---------------------------------------
# Tiv1 = float(input('1st number = '))
# Tiv2 = float(input('2nd number = '))
# if Tiv1 > Tiv2:
#     print(Tiv1)
# else:
#     print(Tiv2)
# ---------------------------------------
# Xndir 2
# ---------------------------------------
# Age1 = int(input('Age 1 = '))
# Age2 = int(input('Age 2 = '))
# Age3 = int(input('Age 3 = '))

# if Age1 > Age2 > Age3:
#     print('Oldest 1st ',Age1)
    
# elif Age1 < Age2 > Age3:
#     print('Oldest 2nd ',Age2)

# else:
#     print('Oldest 3rd ',Age3)


# if Age1 > Age2 > Age3:
#     print('Youngest 3rd ',Age3)

# elif Age1 < Age2 < Age3:
#     print("Youngest 1st", Age1)

# else:
#     print('Youngest 2nd ',Age2)    
# ---------------------------------------   
# Xndir 3
# ---------------------------------------  
# Tiv1 = str(input('Number 1 = '))
# Tiv2 = str(input('Number 2 = ')) 
# print(Tiv1[::-1])
# print(Tiv2[::-1])
# ---------------------------------------
# Xndir 4
# ---------------------------------------
# Age = int(input('Age is: '))
# Sex = input('Sex is (m or w) ')
# Marital_Status = input('Material Status is (y or n): ')

# if Sex == 'w':
#     print('Woman can work in city')
# elif Sex == 'm':
#     if 20 <= Age <= 40:
#         print('Man can work anywhere ')
#     elif 40 <= Age <= 60:
#         print('Man can work in city')
#     else:
#         print('Error "Man under 20 and upper 60 cant work"')
# else:
#     print('Error')
# ---------------------------------------    
# Xndir 5
# ---------------------------------------
# import random

# tarberak = ['tuxt' , 'qar' , 'mkrat' ]
# im_tarberak = input('tuxt , qar , mkrat')
# pc_tarberak = random.choice(tarberak)

# if im_tarberak == pc_tarberak:
#     print('Voch voqi')

# elif(im_tarberak == "qar" and pc_tarberak == "mkrta") or \
# (im_tarberak == "tuxt" and pc_tarberak == "qar") or \
# (im_tarberak == "mkrta" and pc_tarberak == "tuxt"):
#     print("You win! (You have 1 point)")
# else:
#     print('PC is win')

# ---------------------------------------
# Xndir 6
# ---------------------------------------
# import random

# my_follow = int(input('My followres are: '))
# pc_follow = random.randint(1,10000)

# if my_follow > (pc_follow * 20) / 100:
#     print('You are the blogger')
# else:
#     print('PC is more popular')
# ---------------------------------------
# Xndir 7
# ---------------------------------------
# Chanaparh = 12
# Pc_time = 0.05
# es_time = Pc_time + (Pc_time * 10)/100
# print('Im aragutyun = ', 12 / es_time, 'KM/H')
#  ---------------------------------------
# Xndir 8
#  ---------------------------------------
# Body_temp = float(input('Enter your body temp: '))

# if Body_temp >= 37:
#     print('Take paracetamol:')

#     if Body_temp >= 38:
#         print('Take Nurofen:')

#         if Body_temp >= 39:
#             print('Call doctor')

# else:
#     print('You are healthy')
# 