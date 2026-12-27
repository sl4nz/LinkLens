# > LinkLens

A beginner-friendly cybersecurity and education tool built with Python and HTML. LinkLens dissects suspicious URLs into their core components and checks for common phishing red flags, generating a clean, dark-themed HTML safety report in your browser.

## Features
* **URL X-Ray Breakdown:** Splits any link into its **Protocol** (`http`/`https`), **Real Domain**, and **Path** using Python's `urllib.parse` so users can see where a link actually leads.
* **Phishing Red-Flag Detection:** Scans for unencrypted `http://` connections, `@` domain-masking tricks, URL shorteners (`bit.ly`, `tinyurl`), unusually long URLs, and common scam/gaming bait keywords.
* **Visual HTML Report:** Automatically fills in `template.html` with a color-coded risk badge (`Low`, `Medium`, or `High Risk`) and opens `report.html` in your default browser.

## How to Run
1. Make sure Python 3 is installed on your computer (no external libraries required).
2. Keep `LinkLens.py` and `template.html` in the same folder.
3. Run the script in your terminal:

```bash
python LinkLens.py
```
*(Or `py LinkLens.py` on Windows.)*

4. Enter any URL to inspect, and `report.html` will automatically open in your web browser.

---
*Built by [sl4nz](https://github.com).*
