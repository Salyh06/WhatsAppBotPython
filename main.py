# Copyright (C) 2026 [Adınız Soyadınız]
#
# This program is free software: you can redistribute it and/or modify
# it under the terms of the GNU General Public License as published by
# the Free Software Foundation, either version 3 of the License, or
# (at your option) any later version.
#
# This program is distributed in the hope that it will be useful,
# but WITHOUT ANY WARRANTY; without even the implied warranty of
# MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
# GNU General Public License for more details.
#
# You should have received a copy of the GNU General Public License
# along with this program.  If not, see <https://www.gnu.org/licenses/>.

import os
import random
import time
import pandas as pd
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, NoSuchElementException

def human_like_typing(element, text):
    """Simulates human typing with random delays between keystrokes."""
    for char in text:
        element.send_keys(char)
        time.sleep(random.uniform(0.05, 0.25))

def start_bot():
    print("WhatsApp Automation started.")
    
    # Read contacts from CSV
    try:
        df = pd.read_csv("kisiler.csv")
        if df.empty:
            print("Kişi listesi boş veya okunamadı.")
            return
    except FileNotFoundError:
        print("Error: File not found at kisiler.csv")
        return
    except Exception as e:
        print(f"Error reading CSV file: {e}")
        return

    print("Initializing WebDriver...")
    
    # Set up Chrome options
    options = Options()
    profile_path = os.path.join(os.getcwd(), "BotProfile")
    options.add_argument(f"--user-data-dir={profile_path}")
    options.add_experimental_option("excludeSwitches", ["enable-automation"])
    
    # Initialize the WebDriver (assuming chromedriver is in PATH or handled by selenium manager)
    try:
        driver = webdriver.Chrome(options=options)
    except Exception as e:
        print(f"Failed to start WebDriver. Ensure Chrome is installed. Error: {e}")
        return
    
    try:
        print("Navigating to WhatsApp Web...")
        driver.get("https://web.whatsapp.com")
        
        print("Waiting for WhatsApp Web to load. Please scan QR Code if needed.")
        wait = WebDriverWait(driver, 60)
        search_box_xpath = "//div[@contenteditable='true' and @data-tab='3']"
        
        try:
            wait.until(EC.visibility_of_element_located((By.XPATH, search_box_xpath)))
            print("WhatsApp Web loaded successfully.")
        except TimeoutException:
            print("Timeout waiting for WhatsApp Web to load.")
            return

        for index, row in df.iterrows():
            name = row['Name']
            message = row['Message']
            
            try:
                print(f"Will send message to: {name}")
                
                # a. Arama kutusunu bul, Clear() ile temizle
                search_box = driver.find_element(By.XPATH, search_box_xpath)
                search_box.clear()
                
                # Rastgele bekleme: Arama kutusunu bulduktan sonra (1-2 saniye)
                time.sleep(random.uniform(1, 2))
                
                # İsim yazma (İnsan gibi)
                human_like_typing(search_box, name)
                
                # Rastgele bekleme: İsmi yazdıktan sonra (2-3.5 saniye)
                time.sleep(random.uniform(2, 3.5))

                # c. Çıkan ilk sonuca tıklatmak için ENTER
                search_box.send_keys(Keys.ENTER)
                
                # Rastgele bekleme: Sohbete tıkladıktan sonra (1.5-3 saniye)
                time.sleep(random.uniform(1.5, 3))

                # d. Sağ tarafta açılan sohbet penceresindeki mesaj yazma kutusunu bul.
                message_box_xpath = "//div[@contenteditable='true' and @data-tab='10']"
                message_box = wait.until(EC.visibility_of_element_located((By.XPATH, message_box_xpath)))

                # e. Kutucuğa mesajı insan gibi gönder be ENTER a bas
                human_like_typing(message_box, message)
                message_box.send_keys(Keys.ENTER)

                # f. Spam tespiti ve ban riskini azaltmak için döngünün sonuna Task.Delay ekle (5-12 sn).
                time.sleep(random.uniform(5, 12))
                
            except NoSuchElementException as e:
                print(f"Element not found for contact {name}: {e}")
                continue
            except TimeoutException as e:
                print(f"Timeout waiting for element for contact {name}: {e}")
                continue
            except Exception as e:
                print(f"Unexpected error for contact {name}: {e}")
                continue

    finally:
        print("Closing WebDriver...")
        driver.quit()

if __name__ == "__main__":
    start_bot()
