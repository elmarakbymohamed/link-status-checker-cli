# 🔗 Link Status Checker CLI

![Python](https://img.shields.io/badge/python-3.7+-blue.svg)  
![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)  
![Status](https://img.shields.io/badge/status-stable-success.svg)  
![BeautifulSoup](https://img.shields.io/badge/BeautifulSoup-4.12.2-lightgreen)  
![Requests](https://img.shields.io/badge/Requests-2.31.0-orange)


**Author:** Mohamed Elmarakby  
**Version:** 1.0  

---

## 💡 Motivation

This project was developed as part of my continuous Python learning journey through the **Google Crash Course on Python**.  
After completing my previous **CLI Calculator**, I wanted to dive deeper into **web scraping**, **HTTP requests**, and **error handling** in real-world scenarios.  
The result is a practical CLI tool that quickly checks whether all links on a webpage are valid — a helpful utility for developers, writers, and SEO testers alike.

---

## 📖 Introduction

The **Link Status Checker CLI** is a simple yet powerful command-line tool written in Python.  
It scans a given webpage, extracts all `<a href>` links, and checks whether each one is **working** or **broken**.  
With clear visual feedback and a final summary, it’s ideal for anyone maintaining websites or verifying external resources.

---

## 📚 Table of Contents

- [Motivation](#-motivation)  
- [Introduction](#-introduction)  
- [Demo](#-demo)  
- [Features](#-features)  
- [Installation](#-installation)  
- [Usage](#-usage)  
- [Example Session](#-example-session)  
- [Feature Table](#-feature-table)  
- [File Structure](#-file-structure)  
- [Dependencies](#-dependencies)  
- [Configuration](#-configuration)  
- [Troubleshooting](#-troubleshooting)  
- [Contributing](#-contributing)  
- [Author](#-author)  
- [License](#-license)

---

## 🖥️ Demo

<p align="center">
  <img src="demo.png" alt="Link Status Checker CLI Demo" width="70%">
</p>

Example terminal output:

```
🔗 Link Status Checker CLI
----------------------------------------
Enter website URL (e.g., https://example.com): https://example.com

[🔍] Fetching links...
[✅] Found 8 links. Checking status...

[1/8] 🟢 WORKING | https://example.com/about
[2/8] 🔴 BROKEN  | https://example.com/contact
...

📊 Summary
----------------------------------------
Total links checked : 8
✅ Working          : 7
❌ Broken           : 1
----------------------------------------
✨ Scan complete! ✨
```

---

## ✨ Features

- 🌐 Fetches and validates all `<a href>` links from a webpage  
- 🧠 Automatically **normalizes relative URLs** to absolute ones  
- 🚫 Skips **mailto:** and **javascript:** links  
- ⚡ Uses **HEAD** (and fallback **GET**) requests for reliability  
- 📋 Displays a live, numbered status report in the terminal  
- 🩺 Handles timeouts and unreachable sites gracefully  
- 📊 Generates a simple **summary table** at the end of each run  

---

## ⚙️ Installation

1. Ensure **Python 3.7+** is installed on your system.  
2. Clone this repository:

   ```bash
   git clone https://github.com/elmarakbymohamed/link-status-checker-cli.git
   cd link-status-checker-cli
   ```

3. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

4. You’re all set to use the CLI!

---

## 🚀 Usage

Run the tool in your terminal:

```bash
python link_status_checker.py
```

Then enter a website URL when prompted:

```
Enter website URL (e.g., https://example.com): https://openai.com
```

The script will check each link’s status and print the results in real time.

---

## 🧩 Example Session

```
🔗 Link Status Checker CLI
----------------------------------------
Enter website URL (e.g., https://example.com): https://openai.com

[🔍] Fetching links...
[✅] Found 25 links. Checking status...

[1/25] 🟢 WORKING | https://openai.com/blog
[2/25] 🟢 WORKING | https://platform.openai.com
[3/25] 🔴 BROKEN  | https://old.openai.com/about

📊 Summary
----------------------------------------
Total links checked : 25
✅ Working          : 23
❌ Broken           : 2
----------------------------------------
✨ Scan complete! ✨
```

---

## 🧮 Feature Table

| Function | Description | Example |
|-----------|--------------|----------|
| `fetch_links()` | Extracts all unique `<a href>` links from a page | `fetch_links("https://example.com")` |
| `check_link()` | Verifies if a link returns status < 400 | `check_link("https://google.com")` |
| `normalize_url()` | Converts relative URLs to absolute form | `/about` → `https://example.com/about` |

---

## 🗂️ File Structure

```
link-status-checker-cli/
│
├── link_status_checker.py   # Main CLI script
├── requirements.txt         # Dependencies
├── demo.png                 # Screenshot of CLI demo (optional)
└── README.md                # Project documentation
```

---

## 🧱 Dependencies

The required Python libraries are listed below:

```txt
requests==2.31.0
beautifulsoup4==4.12.2
```

Install them via:

```bash
pip install -r requirements.txt
```

---

## 🔧 Configuration

No setup required out of the box!  
If desired, you can adjust the **user-agent** or **timeout** values inside the script:

```python
HEADERS = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"}
```

and:

```python
requests.get(..., timeout=8)
requests.head(..., timeout=5)
```

---

## 🩺 Troubleshooting

| Issue | Possible Cause | Solution |
|-------|----------------|-----------|
| `⚠️ No links found or page unreachable.` | Invalid or protected page | Check the URL or try another one |
| `requests.exceptions.Timeout` | Slow server | Increase timeout values |
| `SSL Error` | Bad SSL certificate | Use `verify=False` (not recommended for production) |

---

## 🤝 Contributing

Contributions and feature suggestions are always welcome!  
You can fork the repository and submit a pull request to enhance performance, improve output formatting, or add features like **multi-page crawling**.

---

## 👤 Author

- **Mohamed Elmarakby** — Developer & Maintainer  
  [GitHub Profile](https://github.com/elmarakbymohamed)

---

## 📜 License

This project is licensed under the [MIT License](https://opensource.org/license/MIT).  
You are free to use, modify, and distribute it for learning or personal use.

---


