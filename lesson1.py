# Xndir 1

# Celsus = float(input('Enter Celsus : '))
# Faren = (Celsus * 9/5) + 32
# print(Faren, 'F')

# Xndir 2

# Faren = float(input('Enter Faren : '))
# Celsus = ((Faren - 32) * 5) / 9
# print(Celsus, 'C')

# Xndir 3

# Min = float(input('Enter Min: '))
# Second = Min * 60
# print(Second, 'S')

# Xndir 4

# Day = float(input('Day: '))
# Minut = (Day * 24) * 60
# Second = Minut * 60
# print(Second, 'S:', type(Second))

# Xndir 5

# Ankyun_1 = float(input('Ankyun 1: '))
# Ankyun_1 <= 90
# Ankyun_2 = float(input('Ankyun 2: '))
# Ankyun_2 <= 90
# Ankyun_3 = 180 - (Ankyun_1 + Ankyun_2)
# print('Ankyun 3:',Ankyun_3)

# Xndir 6

# Ankyun_1 = float(input('Ankyun 1: '))
# Ankyun_2 = float(input('Ankyun 2: '))
# Ankyun_3 = 180 - (Ankyun_1 + Ankyun_2)
# print('Ankyun 3:',Ankyun_3)

# Xndir 7

# Tiv = float(input('Tiv: '))
# print(Tiv >= 100)

# Xndir 8 

# Tiv = float(input('Tiv: '))
# print(Tiv % 400 == 0)

# Xndir 9

# R = float(input('R ='))
# Ptuyt = 2 * (3.14 * R)
# print(5 * Ptuyt, 'M') 

# Xndir 10

# R = float(input('R = '))
# Tramagic = 2 * R
# Erkarutyun = 2 * 3.14 * R
# Makeres = 3.14 * R * R
# Gndi_caval = 4/3 * 3.14 * R * R * R
# print('Tramagic = ', Tramagic)
# print('Erkarutyun = ',Erkarutyun)
# print('Makeres = ', Makeres,)
# print('Gndi Caval = ', Gndi_caval)

# Xndir 11

# Tariq = int(input('Tariq: '))
# Cnvac_tari = 2025 - Tariq
# print(Cnvac_tari, 'tvakan')

# -----------------------------------

# x = float(input('Tiv arajin: '))
# y = float(input('Tiv erkrord: '))
# print((x >= y) * x + (x < y) * y)

# Shun = int(input('Dog age: '))
# if Shun == 1:
#     Mard =  10.5
#     print('Mard = ',Mard)
# elif Shun == 2:
#     Mard =  2 * 10.5
#     print('Mard = ',Mard)
# else:
#     Mard = 3
#     Shun = 10,5
#     print('Mard =',Mard +  2 * Shun + 4 )

# import random

# random.seed(2)
# print(random.randint(1, 100))

# print(random.random())

# import random
# import math

# # ================= House & Residents classes =================
# class House:
#     def __init__(self):
#         self.money = 100         
#         self.food = 50           
#         self.cat_food = 30       
#         self.dirt = 0
#         # stats
#         self.total_earned = 0
#         self.total_food_eaten_by_people = 0
#         self.total_cat_food_eaten = 0
#         self.furs_bought = 0

# class Person:
#     def __init__(self, name, house):
#         self.name = name
#         self.house = house
#         self.satiety = 30    
#         self.happiness = 100
#         self.alive = True

#     def eat(self):
#         # Adults can eat max 30 units per action. Each 1 unit food -> +1 satiety.
#         need = 30
#         take = min(need, self.house.food)
#         if take > 0:
#             self.house.food -= take
#             self.house.total_food_eaten_by_people += take
#             self.satiety += take
#             # eating does not reduce satiety further
#             return True
#         return False

#     def pet_cat(self):
#         # petting +5 happiness, costs action (so -10 satiety)
#         self.happiness += 5
#         self.satiety -= 10

#     def decrease_if_not_eating(self):
#         # any action except eating reduces satiety by 10
#         self.satiety -= 10

#     def check_death(self):
#         if self.satiety <= 0:
#             self.alive = False
#             # dead of hunger
#             return f"{self.name} died of hunger"
#         if self.happiness < 10:
#             self.alive = False
#             return f"{self.name} died of depression"
#         return None

# class Husband(Person):
#     def work(self):
#         # Husband works: after work adds 150 money to house
#         self.house.money += 150
#         self.house.total_earned += 150
#         # working is an action => reduces satiety by 10
#         self.satiety -= 10

#     def play(self):
#         # play computer: +20 happiness, -10 satiety
#         self.happiness += 20
#         self.satiety -= 10

# class Wife(Person):
#     def buy_food(self):
#         # Food costs: 10 money -> 10 units (i.e. 1 money per unit)
#         # Let's buy 50 units when buying (or as much as possible for money)
#         amount_units = 50
#         cost = amount_units  # 1 money per unit
#         if self.house.money >= cost:
#             self.house.money -= cost
#             self.house.food += amount_units
#             # buying is an action -> -10 satiety
#             self.satiety -= 10
#             return True
#         return False

#     def buy_cat_food(self):
#         # buy 10 units cat food for 10 money by default (or 50 if money allows)
#         amount_units = 30
#         cost = amount_units  # 1 money per unit price same
#         if self.house.money >= cost:
#             self.house.money -= cost
#             self.house.cat_food += amount_units
#             self.satiety -= 10
#             return True
#         return False

#     def buy_fur(self):
#         # Fur costs 350, gives +60 happiness
#         if self.house.money >= 350:
#             self.house.money -= 350
#             self.happiness += 60
#             self.house.furs_bought += 1
#             self.satiety -= 10
#             return True
#         return False

#     def clean(self):
#         # cleaning removes up to 100 dirt per action
#         removed = min(100, self.house.dirt)
#         self.house.dirt -= removed
#         self.satiety -= 10
#         return removed

# class Cat:
#     def __init__(self, name, house):
#         self.name = name
#         self.house = house
#         self.satiety = 30
#         self.alive = True

#     def eat(self):
#         # Cat eats max 10 units; each unit gives +2 satiety
#         take = min(10, self.house.cat_food)
#         if take > 0:
#             self.house.cat_food -= take
#             self.house.total_cat_food_eaten += take
#             self.satiety += 2 * take
#             return True
#         return False

#     def sleep(self):
#         # sleeping costs action -> -10 satiety
#         self.satiety -= 10

#     def scratch_wallpaper(self):
#         # costs -10 satiety and increases dirt by 5
#         self.satiety -= 10
#         self.house.dirt += 5

#     def check_death(self):
#         if self.satiety <= 0:
#             self.alive = False
#             return f"Cat {self.name} died of hunger"
#         return None

# # ================= Simulation strategy =================
# def simulate(steps=365, verbose=False):
#     house = House()
#     husband = Husband("Husband", house)
#     wife = Wife("Wife", house)
#     cat = Cat("Cat", house)

#     residents = [husband, wife]

#     for day in range(1, steps + 1):
#         if verbose:
#             print(f"\n=== Day {day} ===")
#             print(f"Money: {house.money}, Food: {house.food}, CatFood: {house.cat_food}, Dirt: {house.dirt}")
#             print(f"Husband sat/hap: {husband.satiety:.1f}/{husband.happiness:.1f}")
#             print(f"Wife sat/hap:    {wife.satiety:.1f}/{wife.happiness:.1f}")
#             print(f"Cat sat: {cat.satiety:.1f}")

#         # Dirt increases each day by 5
#         house.dirt += 5

#         # --- Husband's action decision ---
#         if husband.satiety <= 20:
#             # eat if possible
#             ate = husband.eat()
#             if verbose: print("Husband eats." if ate else "Husband wanted to eat but no food!")
#         else:
#             # if not enough money for essentials and wife can't buy this day, work
#             if house.money < 150:
#                 husband.work()
#                 if verbose: print("Husband works (+150).")
#             else:
#                 # keep happiness up: if husband happiness low -> play
#                 if husband.happiness < 50:
#                     husband.play()
#                     if verbose: print("Husband plays (+20 happiness).")
#                 else:
#                     # otherwise sometimes work or pet cat or play
#                     action = random.choice(["work", "play", "pet"])
#                     if action == "work":
#                         husband.work()
#                         if verbose: print("Husband works (+150).")
#                     elif action == "play":
#                         husband.play()
#                         if verbose: print("Husband plays.")
#                     else:
#                         husband.pet_cat()
#                         if verbose: print("Husband pets cat (+5 happiness).")

#         # Check husband death
#         death = husband.check_death()
#         if death:
#             if verbose: print(death)
#             return report(day, house, husband, wife, cat, death)

#         # --- Wife's action decision ---
#         if wife.satiety <= 20:
#             ate = wife.eat()
#             if verbose: print("Wife eats." if ate else "Wife wanted to eat but no food!")
#         else:
#             # priorities: buy cat food if low, buy food if low, clean if dirt big, buy fur if can and not bought too many
#             if house.cat_food < 10:
#                 bought = wife.buy_cat_food()
#                 if verbose: print("Wife buys cat food." if bought else "Wife couldn't buy cat food.")
#             elif house.food < 20:
#                 bought = wife.buy_food()
#                 if verbose: print("Wife buys human food." if bought else "Wife couldn't buy food.")
#             elif house.dirt > 90:
#                 removed = wife.clean()
#                 if verbose: print(f"Wife cleans, removed {removed} dirt.")
#             elif house.money >= 350 and house.furs_bought == 0:
#                 bought_fur = wife.buy_fur()
#                 if verbose: print("Wife buys fur (+60 happiness)." if bought_fur else "Wife couldn't buy fur.")
#             else:
#                 # do small actions: pet cat or clean a bit or play (pet for happiness)
#                 action = random.choice(["pet", "clean_small", "nothing"])
#                 if action == "pet":
#                     wife.pet_cat()
#                     if verbose: print("Wife pets cat (+5 happiness).")
#                 elif action == "clean_small":
#                     removed = wife.clean()
#                     if verbose: print(f"Wife cleans a bit, removed {removed} dirt.")
#                 else:
#                     # do nothing meaningful -> still costs -10 satiety
#                     wife.satiety -= 10
#                     if verbose: print("Wife rests (costs satiety).")

#         # Check wife death
#         death = wife.check_death()
#         if death:
#             if verbose: print(death)
#             return report(day, house, husband, wife, cat, death)

#         # Dirt > 90 -> happiness falls by 10 per person per day
#         if house.dirt > 90:
#             husband.happiness -= 10
#             wife.happiness -= 10
#             if verbose: print("House too dirty -> people lose 10 happiness.")

#         # Cap happiness and satiety sensibly
#         husband.happiness = min(husband.happiness, 200)
#         wife.happiness = min(wife.happiness, 200)
#         husband.satiety = min(husband.satiety, 200)
#         wife.satiety = min(wife.satiety, 200)

#         # --- Cat action decision ---
#         # Cat: if satiety low -> eat; else scratch or sleep (random)
#         if cat.satiety <= 10:
#             ate = cat.eat()
#             if verbose: print("Cat eats." if ate else "Cat wanted to eat but no cat food!")
#         else:
#             # choose scratch with some probability
#             action = random.choices(["sleep", "scratch"], weights=[0.6, 0.4])[0]
#             if action == "sleep":
#                 cat.sleep()
#                 if verbose: print("Cat sleeps.")
#             else:
#                 cat.scratch_wallpaper()
#                 if verbose: print("Cat scratches wallpaper (+5 dirt).")

#         # Check cat death
#         death = cat.check_death()
#         if death:
#             if verbose: print(death)
#             return report(day, house, husband, wife, cat, death)

#         # Cap cat satiety
#         cat.satiety = min(cat.satiety, 200)

#         # End of day summary if verbose
#         if verbose:
#             print(f"End of day {day} summary: Money {house.money}, Food {house.food}, CatFood {house.cat_food}, Dirt {house.dirt}")
#             print(f"Husband sat/hap: {husband.satiety:.1f}/{husband.happiness:.1f}")
#             print(f"Wife sat/hap:    {wife.satiety:.1f}/{wife.happiness:.1f}")
#             print(f"Cat sat: {cat.satiety:.1f}")

#     # survived entire period
#     return report(steps, house, husband, wife, cat, None)

# def report(day, house, husband, wife, cat, death_reason):
#     print("\n=== Simulation result ===")
#     if death_reason:
#         print(f"Stopped on day {day} because: {death_reason}")
#     else:
#         print(f"Survived {day} days (full simulation).")

#     print(f"Final money: {house.money}")
#     print(f"Total earned: {house.total_earned}")
#     print(f"Final food in fridge: {house.food}")
#     print(f"Final cat food: {house.cat_food}")
#     print(f"Total human food eaten: {house.total_food_eaten_by_people}")
#     print(f"Total cat food eaten (units): {house.total_cat_food_eaten}")
#     print(f"Furs bought: {house.furs_bought}")
#     print(f"Final dirt level: {house.dirt}")
#     print(f"Husband alive: {husband.alive}, satiety {husband.satiety:.1f}, happiness {husband.happiness:.1f}")
#     print(f"Wife alive: {wife.alive}, satiety {wife.satiety:.1f}, happiness {wife.happiness:.1f}")
#     print(f"Cat alive: {cat.alive}, satiety {cat.satiety:.1f}")
#     return {
#         "day": day,
#         "house": house,
#         "husband": husband,
#         "wife": wife,
#         "cat": cat,
#         "death": death_reason
#     }

# # ================= Run simulation =================
# if __name__ == "__main__":
#     # verbose=True for detailed day-by-day log
#     result = simulate(steps=365, verbose=False)
