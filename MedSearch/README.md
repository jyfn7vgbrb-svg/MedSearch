![MedSearch](../banner.png)
# 🏥 MedSearch
MedSearch is a Python web scraper built with Selenium. It opens the doctors page of [chaika.am](https://chaika.am/hy/doctors), collects every doctor's name and specialty, prints them, and saves them as JSON and CSV for further analysis.

## 🚀 Features

- Automated scraping with Selenium WebDriver
- Waits for the page to load instead of using fixed delays
- Saves results to `data/doctors.json` and `data/doctors.csv` (UTF-8, Armenian text supported)
- Optional headless mode (no browser window)
- Clear error messages if the page or browser fails

## 🛠️ Technologies Used

- Python 3.9+
- Selenium 4
- Google Chrome

## 📂 Project Structure

```text
MedSearch/
├── data/              # Scraped results (created automatically)
├── parser.py          # Main scraper
├── requirements.txt
├── LICENSE
├── README.md
└── .gitignore
```

## ⚙️ Installation

### 1. Clone the repository

```bash
git clone https://github.com/jyfn7vgbrb-svg/MedSearch.git
cd MedSearch
```

### 2. Create a virtual environment

Linux / macOS:

```bash
python3 -m venv venv
source venv/bin/activate
```

Windows:

```bash
python -m venv venv
venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

You only need Google Chrome installed. Selenium 4.6+ downloads the matching ChromeDriver automatically.

## ▶️ Usage

```bash
python parser.py
```

Run without opening a browser window:

```bash
python parser.py --headless
```

## 📊 Example Output

`data/doctors.json`:

```json
[
  {
    "name": "Doctor's full name",
    "specialty": "Cardiologist"
  }
]
```

## 📈 Possible Improvements

- Collect more details (experience, branch, schedule)
- Search doctors by specialty
- Store data in a database
- Schedule regular scraping runs
- Docker containerization

## 📄 License

This project is licensed under the MIT License. See [LICENSE](LICENSE).

## 👨‍💻 Author

**Erik Hovhannisyan**

GitHub: [jyfn7vgbrb-svg](https://github.com/jyfn7vgbrb-svg)
