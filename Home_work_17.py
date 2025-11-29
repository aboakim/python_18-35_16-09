# from selenium.webdriver.common.by import By
# import time

# class Rate_page:
#     def __init__(self, driver):
#         self.driver = driver

#     def get_usd_rate(self):
#         time.sleep(2)
#         current_usd_rate = self.driver.find_element(By.XPATH,"(//div[@class='flex items-center justify-center min-w-[9rem] w-[33.333%]']/div)[2]")
#         usd_rate = float(current_usd_rate.text)
#         return usd_rate