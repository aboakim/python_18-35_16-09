from selenium import webdriver
from selenium.webdriver.common.by import By
import time
driver = webdriver.Chrome()
driver.maximize_window()
try:
    driver.get(url = 'https://www.list.am/am/')
    time.sleep(1)
    driver.find_element(By.XPATH,"//div/a[@href='/am/category/16']").click()
    time.sleep(1)
    driver.find_element(By.XPATH,"//div/a[@original-title='Մարդատար ավտոմեքենաներ']").click()
    time.sleep(1)
    driver.find_element(By.XPATH,"//div/a[normalize-space(text())='Մարդատար ավտոմեքենաներ']").click()
    time.sleep(1)
    driver.find_element(By.CSS_SELECTOR,"#ff > div:nth-child(5) > div > div.co5 > div.me > img").click()
    time.sleep(1)
    driver.find_element(By.XPATH,"//div[@data-name='BMW']").click()
    time.sleep(10)

except Exception as ex:
    print(ex.__class__.__name__)
finally:
    driver.close()
    driver.quit()


# class BankAccount:
#     def __init__(self, account_number):
#         self.account_number = account_number
#         self.balance = 0
#         self.transactions = []

#     def deposit(self, amount):
#         self.balance += amount
#         self.transactions.append(f"Deposit: +${amount}")

#     def withdraw(self, amount):
#         if amount > self.balance:
#             print("Insufficient funds.")
#         else:
#             self.balance -= amount
#             self.transactions.append(f"Withdrawal: -${amount}")

#     def transfer(self, other_account, amount):
#         if amount > self.balance:
#             print("Insufficient funds for transfer.")
#         else:
#             self.balance -= amount
#             other_account.balance += amount
#             self.transactions.append(f"Transfer to {other_account.account_number}: -${amount}")

#     def generate_statement(self):
#         print("Transaction history:")
#         for t in self.transactions:
#             print(t)

#     def get_balance(self):
#         return self.balance

#     def clear_transactions(self):
#         self.transactions.clear()
