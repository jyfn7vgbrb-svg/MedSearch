"""
MedSearch: collects the list of doctors and their specialties from chaika.am
and saves it to data/doctors.json and data/doctors.csv.

Author: Erik Hovhannisyan
"""

import argparse
import csv
import json
from pathlib import Path

from selenium import webdriver
from selenium.common.exceptions import TimeoutException, WebDriverException
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

URL = "https://chaika.am/hy/doctors"
NAME_CLASS = "dc__name"
SPECS_CLASS = "dc__specs"
OUTPUT_DIR = Path(__file__).resolve().parent / "data"


def create_driver(headless: bool) -> webdriver.Chrome:
    """Start Chrome. Selenium 4.6+ downloads the matching ChromeDriver itself."""
    options = webdriver.ChromeOptions()
    if headless:
        options.add_argument("--headless=new")
    options.add_argument("--window-size=1920,1080")
    return webdriver.Chrome(options=options)


def scrape_doctors(driver: webdriver.Chrome, url: str = URL, timeout: int = 15) -> list[dict]:
    """Open the doctors page and return a list of {"name", "specialty"} dicts."""
    driver.get(url)

    # Wait until the doctor cards are really loaded instead of a fixed sleep.
    WebDriverWait(driver, timeout).until(
        EC.presence_of_all_elements_located((By.CLASS_NAME, NAME_CLASS))
    )

    names = driver.find_elements(By.CLASS_NAME, NAME_CLASS)
    specs = driver.find_elements(By.CLASS_NAME, SPECS_CLASS)

    if len(names) != len(specs):
        print(f"Warning: found {len(names)} names but {len(specs)} specialties; "
              "some rows may be shifted.")

    doctors = []
    for name_el, spec_el in zip(names, specs):
        name = name_el.text.strip()
        if name:
            doctors.append({"name": name, "specialty": spec_el.text.strip()})
    return doctors


def save_results(doctors: list[dict], output_dir: Path = OUTPUT_DIR) -> None:
    """Save the results as JSON and CSV (UTF-8, so Armenian text stays readable)."""
    output_dir.mkdir(parents=True, exist_ok=True)

    json_path = output_dir / "doctors.json"
    with json_path.open("w", encoding="utf-8") as f:
        json.dump(doctors, f, ensure_ascii=False, indent=2)

    csv_path = output_dir / "doctors.csv"
    with csv_path.open("w", encoding="utf-8-sig", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=["name", "specialty"])
        writer.writeheader()
        writer.writerows(doctors)

    print(f"Saved {len(doctors)} doctors to {json_path} and {csv_path}")


def main() -> None:
    parser = argparse.ArgumentParser(description="Scrape doctors from chaika.am")
    parser.add_argument("--headless", action="store_true",
                        help="run Chrome without opening a window")
    args = parser.parse_args()

    driver = None
    try:
        driver = create_driver(args.headless)
        doctors = scrape_doctors(driver)
        for doc in doctors:
            print(f"{doc['name']} --> {doc['specialty']}")
            print("-" * 46)
        save_results(doctors)
    except TimeoutException:
        print("Error: the page did not load the doctor list in time.")
    except WebDriverException as ex:
        print(f"Browser error: {ex.msg}")
    finally:
        if driver is not None:
            driver.quit()


if __name__ == "__main__":
    main()
