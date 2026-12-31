from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as ec
from selenium.webdriver.common.keys import Keys
import csv

chrome_options = webdriver.ChromeOptions()
chrome_options.add_experimental_option("detach", True)


driver = webdriver.Chrome(options=chrome_options)
driver.get("https://www.nutritionvalue.org/Pasta%2C_enriched%2C_dry_nutritional_value.html")

wait = WebDriverWait(driver, 3)

search = wait.until(ec.element_to_be_clickable((By.XPATH, '//*[@id="main"]/tbody[1]/tr[3]/td/div[1]/a[2]')))
search.click()

search_value = driver.find_element(By.XPATH, '//*[@id="search-box"]')
search_value.send_keys("Samosa")
search_value.send_keys(Keys.ENTER)

value = wait.until(ec.element_to_be_clickable((By.XPATH, '//*[@id="food-search-results"]/tbody/tr[1]/td[1]/a')))
driver.execute_script(
    "arguments[0].scrollIntoView({block: 'center'});",
    value
)
value.click()

amount = wait.until(ec.element_to_be_clickable((By.XPATH, '//*[@id="serving-size"]')))
driver.execute_script(
    "arguments[0].scrollIntoView({block: 'center'});",
    amount
)

calories = wait.until(ec.element_to_be_clickable((By.XPATH, '//*[@id="calories"]'))).text
fat = wait.until(ec.element_to_be_clickable((By.XPATH, '//*[@id="nutrition-label"]/tbody/tr/td/table/tbody/tr[10]/td[1]'))).text.split()[2]
chloesterol = wait.until(ec.element_to_be_clickable((By.XPATH, '//*[@id="nutrition-label"]/tbody/tr/td/table/tbody/tr[14]/td[1]'))).text.split()[1]

sodium = wait.until(ec.element_to_be_clickable((By.XPATH, '//*[@id="nutrition-label"]/tbody/tr/td/table/tbody/tr[16]/td[1]'))).text.split()[1]
carbohydrate = wait.until(ec.element_to_be_clickable((By.XPATH, '//*[@id="nutrition-label"]/tbody/tr/td/table/tbody/tr[18]/td[1]'))).text.split()[2]
protein = wait.until(ec.element_to_be_clickable((By.XPATH, '//*[@id="nutrition-label"]/tbody/tr/td/table/tbody/tr[24]/td[1]'))).text.split()[1]

print(f"Portion Size: {amount.text}\nCalories {calories}g\n{fat}\n{chloesterol}\n{sodium}\n{carbohydrate}\n{protein}")

size = f"Portion Size {amount.text}"
cal = f"{calories}g"

with open("my_file.csv", mode="a", newline="") as f:
    writer = csv.writer(f)
    writer.writerow([
        "Food",
        "Portion Size",
        "Calories",
        "Fat",
        "Cholesterol",
        "Sodium",
        "Carbohydrates",
        "Protein"
    ])

    writer.writerow([
        "Samosa",
        amount.text,
        cal,
        fat,
        chloesterol,
        sodium,
        carbohydrate,
        protein
    ])
driver.quit()
