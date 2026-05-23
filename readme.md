# 🕸️ Web Connection Spider Recon

A lightweight, powerful Command Line Interface (CLI) utility built in Python to map, analyze, and intercept all external connections, scripts, styles, and media assets a website loads behind the scenes.

## 🚀 Features
- **Comprehensive Scans:** Automatically extracts and categorizes third-party CDNs, trackers, API endpoints, and outbound links.
- **Granular Classification:** Separates assets into JavaScript, CSS, Media/Images, and External Links.
- **Beautiful Terminal UI:** Implements a clean, responsive layout featuring dynamic loaders and interactive tables powered by `rich`.
- **User-Agent Masquerading:** Includes custom headers to mimic standard browser patterns and prevent blockages.

## 🛠️ Built With
- **Python 3.x**
- **BeautifulSoup4** (HTML Parsing)
- **Requests** (HTTP Networking)
- **Rich** (Terminal UI Formatting)

## 📦 Installation & Setup

1. **Clone the Repository:**
```bash
   git clone https://github.com/prajapatiHardik2008/web_spider_reco.git

pip install -r requirements.txt

💻 Usage
Run the scanner by passing any target URL using the -u or --url flag:

Bash
python recon.py -u [https://github.com](https://github.com)


