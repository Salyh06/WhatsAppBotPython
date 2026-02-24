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


def send_message_by_name(driver, wait, search_box_xpath, name, message):
    """Sends a message by searching for a contact name in WhatsApp Web search box."""
    print(f"  → Searching by name: {name}")

    # Arama kutusunu bul ve temizle
    search_box = driver.find_element(By.XPATH, search_box_xpath)
    search_box.clear()
    time.sleep(random.uniform(1, 2))

    # İsim yazma (İnsan gibi)
    human_like_typing(search_box, name)
    time.sleep(random.uniform(2, 3.5))

    # Çıkan ilk sonuca tıklamak için ENTER
    search_box.send_keys(Keys.ENTER)
    time.sleep(random.uniform(1.5, 3))

    # Mesaj yazma kutusunu bul
    message_box_xpath = "//div[@contenteditable='true' and @data-tab='10']"
    message_box = wait.until(EC.visibility_of_element_located((By.XPATH, message_box_xpath)))

    # Mesajı insan gibi yaz ve gönder
    human_like_typing(message_box, message)
    message_box.send_keys(Keys.ENTER)

    print(f"  ✓ Message sent to '{name}' via name search.")


def send_message_by_phone(driver, wait, phone, message):
    """Sends a message by navigating directly to a phone number URL.
    
    Uses WhatsApp Web's direct URL feature:
    https://web.whatsapp.com/send?phone=PHONE_NUMBER
    This works even if the contact is not saved in the address book.
    """
    print(f"  → Sending by phone number: {phone}")

    # Telefon numarasını temizle (boşluk, +, - gibi karakterleri kaldır)
    clean_phone = str(phone).strip().replace(" ", "").replace("-", "").replace("+", "")

    # Doğrudan telefon numarası URL'sine git
    driver.get(f"https://web.whatsapp.com/send?phone={clean_phone}")
    time.sleep(random.uniform(3, 5))

    # Mesaj yazma kutusunu bekle
    message_box_xpath = "//div[@contenteditable='true' and @data-tab='10']"
    message_box = wait.until(EC.visibility_of_element_located((By.XPATH, message_box_xpath)))

    # Mesajı insan gibi yaz ve gönder
    human_like_typing(message_box, message)
    message_box.send_keys(Keys.ENTER)

    print(f"  ✓ Message sent to '{phone}' via phone number.")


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

    # NaN değerlerini boş string ile değiştir
    df = df.fillna("")

    print(f"Loaded {len(df)} contact(s) from CSV.")
    print("Initializing WebDriver...")

    # Set up Chrome options
    options = Options()
    profile_path = os.path.join(os.getcwd(), "BotProfile")
    options.add_argument(f"--user-data-dir={profile_path}")
    options.add_experimental_option("excludeSwitches", ["enable-automation"])

    # Initialize the WebDriver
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
            name = str(row.get("Name", "")).strip()
            phone = str(row.get("Phone", "")).strip()
            message = str(row.get("Message", "")).strip()

            if not message:
                print(f"[{index + 1}] Skipping row: No message defined.")
                continue

            try:
                if phone:
                    # Telefon numarası varsa, numara ile gönder (öncelikli)
                    print(f"[{index + 1}] Sending to phone: {phone}")
                    send_message_by_phone(driver, wait, phone, message)
                elif name:
                    # Sadece isim varsa, isim ile ara ve gönder
                    print(f"[{index + 1}] Sending to name: {name}")
                    send_message_by_name(driver, wait, search_box_xpath, name, message)
                else:
                    print(f"[{index + 1}] Skipping row: No name or phone defined.")
                    continue

                # Spam tespiti ve ban riskini azaltmak için bekleme (5-12 sn)
                time.sleep(random.uniform(5, 12))

            except NoSuchElementException as e:
                contact = phone if phone else name
                print(f"Element not found for contact {contact}: {e}")
                continue
            except TimeoutException as e:
                contact = phone if phone else name
                print(f"Timeout waiting for element for contact {contact}: {e}")
                continue
            except Exception as e:
                contact = phone if phone else name
                print(f"Unexpected error for contact {contact}: {e}")
                continue

    finally:
        print("Closing WebDriver...")
        driver.quit()


if __name__ == "__main__":
    start_bot()
