
import html
import webbrowser
from urllib.parse import urlparse

#ask 4 url to inspect.
url = input("Enter a URL to inspect (e.g. https://github.com): ").strip().lower()

#add https:// if user forgot a protocol.
if not url.startswith("http://") and not url.startswith("https://"):
    url = "https://" + url

parsed = urlparse(url)
protocol = parsed.scheme or "None"
domain = parsed.hostname or "Unknown"
path = parsed.path or "/"

risk_score = 0
warnings = []

#phishing red flag check.
if protocol == "http":
    risk_score += 1
    warnings.append("Uses unencrypted HTTP instead of HTTPS.")

if "@" in url:
    risk_score += 1
    warnings.append("Contains '@' symbol, which can hide the real destination domain.")

if "free-nitro" in url or "free-robux" in url or "login-verify" in url:
    risk_score += 1
    warnings.append("Contains common scam or fake-login bait keywords.")

if domain in ["bit.ly", "tinyurl.com"]:
    risk_score += 1
    warnings.append("Uses a URL shortener that hides where the link really goes.")

if len(url) > 75:
    risk_score += 1
    warnings.append("URL is unusually long (over 75 characters).")

#risk level and colors
if risk_score == 0:
    risk_level = "Low Risk: no red flags found by these checks."
    color = "#3fb950"
    warnings.append("No common phishing red flags detected. Always double-check the domain!")
elif risk_score == 1:
    risk_level = "Medium Risk: be cautious."
    color = "#d29922"
else:
    risk_level = "High Risk: likely phishing!"
    color = "#f85149"

#convert warnings list into HTML <li> items.
warnings_html = ""
for item in warnings:
    warnings_html += f"<li>{item}</li>\n"

#replace all placeholders. esc anything that came from the user
with open("template.html", "r", encoding="utf-8") as file:
    page = file.read()

page = page.replace("{{URL}}", html.escape(url))
page = page.replace("{{RISK}}", risk_level)
page = page.replace("{{COLOR}}", color)
page = page.replace("{{PROTOCOL}}", html.escape(protocol))
page = page.replace("{{DOMAIN}}", html.escape(domain))
page = page.replace("{{PATH}}", html.escape(path))
page = page.replace("{{WARNINGS}}", warnings_html)

#save report.html, open in browser
with open("report.html", "w", encoding="utf-8") as file:
    file.write(page)

webbrowser.open("report.html")