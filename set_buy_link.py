"""Puts the buy link from BUY-LINK.txt into the built sales page (site/index.html).
Usage: python3 tools/set_buy_link.py site/index.html BUY-LINK.txt
Sound Check version 1.0 (build 1). Built by Darren Morgan. Copyright (c) 2026 Darren Morgan, PP Records UK."""
import sys, re
page_path, link_path = sys.argv[1], sys.argv[2]
link = ""
for line in open(link_path, encoding="utf-8"):
    line = line.strip()
    if line and not line.startswith("#"):
        link = line; break
page = open(page_path, encoding="utf-8").read()
OLD_HREF = 'href="mailto:info@pprecords.co.uk?subject=Sound%20Check%20beta">Email us to buy</a>'
if OLD_HREF not in page:
    sys.exit("ERROR: the buy button was not found in index.html, so nothing was changed. Is index.html the right version?")
if not link:
    print("No buy link set. The Buy button opens an email to info@pprecords.co.uk."); sys.exit(0)
if not re.match(r"^https://[^\s\"'<>]+$", link):
    sys.exit("ERROR: BUY-LINK.txt must contain one web address starting with https:// and no spaces. Found: " + link)
page = page.replace(OLD_HREF, 'href="' + link + '">Buy Sound Check</a>')
open(page_path, "w", encoding="utf-8").write(page)
print("Buy button now goes to:", link)
