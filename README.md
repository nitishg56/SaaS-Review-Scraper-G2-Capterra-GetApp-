SaaS Review Scraper (G2, Capterra & GetApp)
📌 Project Overview

This project is a Python-based SaaS product review scraper that collects customer reviews from:

G2

Capterra

GetApp (Bonus third source)

The script accepts company name, date range, and review source as inputs and outputs the extracted reviews in JSON format.

⚠️ Since these platforms are JavaScript-rendered, the project uses Playwright instead of traditional HTTP scraping.

✨ Features

Scrapes reviews from multiple SaaS platforms

Supports date range filtering

Uses Playwright to handle JavaScript content

Clean, modular, and extensible architecture

Outputs structured JSON data

Easily extendable to new review sources

🧱 Project Structure
saas-review-scraper/
│
├── scraper/
│   ├── g2.py
│   ├── capterra.py
│   ├── getapp.py
│
├── utils/
│   ├── date_utils.py
│   ├── file_utils.py
│
├── main.py
├── requirements.txt
├── README.md

🛠️ Prerequisites

Python 3.8 or higher

Internet connection

Supported OS: Windows / macOS / Linux

Check Python version:

python --version

📦 Installation Steps (Step-by-Step)
1️⃣ Clone or Download the Project
git clone <repository-url>
cd saas-review-scraper


OR extract the ZIP file and open the folder.

2️⃣ (Recommended) Create Virtual Environment
python -m venv venv


Activate it:

Windows

venv\Scripts\activate


macOS / Linux

source venv/bin/activate

3️⃣ Install Dependencies
pip install -r requirements.txt

4️⃣ Install Playwright Browsers (IMPORTANT)
playwright install


This installs the Chromium browser required for scraping.

▶️ How to Run the Project
Command Format
python main.py --company <company-slug> --source <source> --start <YYYY-MM-DD> --end <YYYY-MM-DD>

🔹 Example Commands
G2 Reviews
python main.py --company slack --source g2 --start 2023-01-01 --end 2024-01-01

Capterra Reviews
python main.py --company slack --source capterra --start 2023-01-01 --end 2024-01-01

GetApp Reviews (Bonus Source)
python main.py --company slack --source getapp --start 2023-01-01 --end 2024-01-01

📄 Output

After execution, a file named output.json is created in the root directory.

Sample Output
[
  {
    "title": "Excellent communication tool",
    "review": "Slack makes team collaboration very efficient.",
    "date": "2024-01-12",
    "source": "G2"
  }
]

⚠️ Important Notes

Company name must match the URL slug used by the platform

✅ slack

❌ Slack Technologies

Scraping speed depends on network and website response

Some reviews may not load if blocked by the platform

🧠 Why Playwright?

G2, Capterra, and GetApp load reviews dynamically using JavaScript.
Traditional tools like requests and BeautifulSoup cannot access this content.

Playwright solves this by:

Running a real browser

Executing JavaScript

Rendering the full page before scraping

🏆 Bonus Requirement Fulfilled

✅ Third SaaS review source integrated (GetApp)

✅ Same CLI interface and JSON output

✅ Modular scraper design

🚀 Future Enhancements

Pagination handling

Sentiment analysis on reviews

CSV export support

Dockerized deployment

Logging and retry mechanisms