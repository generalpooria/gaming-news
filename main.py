from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager

options = Options()
options.headless = True  # can set False for debugging
driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)
driver.get("https://gamerant.com/gaming/")

# wait until at least one title is present
wait = WebDriverWait(driver, 15)
titles = wait.until(EC.presence_of_all_elements_located((By.XPATH, "//h5/a")))


print(f"Found {len(titles)} titles:\n")

#save to file
with open("titles.txt", "w", encoding="utf-8") as f:
    for title in titles:
        f.write(title.text + "\n" + title.get_attribute("href") + "\n\n")
driver.quit()
