# from selenium import webdriver
# from Home_work_17 import Rate_page
# from main2 import Change
# import time

# driver = webdriver.Chrome()
# driver.maximize_window()
# driver.get("https://www.rate.am/hy/armenian-dram-exchange-rates/banks")

# time.sleep(3)  

# page = Rate_page(driver)
# usd_rate = page.get_usd_rate()
# print(f"Current USD rate: {usd_rate}")

# amd_amount = float(input("Enter amount in AMD: "))
# converter = Change(usd_rate)
# usd_value = converter.convert_to_usd(amd_amount)

# print(f"{amd_amount} AMD = {usd_value:.2f} USD")

# driver.quit()
