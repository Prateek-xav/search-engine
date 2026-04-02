import requests
from bs4 import BeautifulSoup
import pandas as pd
from collections import deque

visited = set()
data = []

MAX_PAGES = 30

queue = deque()
start_url = "https://en.wikipedia.org/wiki/Web_scraping"
queue.append(start_url)

while queue and len(visited) < MAX_PAGES:
    url = queue.popleft()

    if url in visited:
        continue

    visited.add(url)
    print(f"[{len(visited)}] Visiting:", url)

    try:
        headers = {"User-Agent": "Mozilla/5.0"}
        response = requests.get(url, headers=headers)

        if response.status_code != 200:
            print("Failed:", response.status_code)
            continue

        soup = BeautifulSoup(response.text, "html.parser")

        # 🔹 Extract text
        paragraphs = soup.find_all("p")
        text = " ".join([p.text.strip() for p in paragraphs])

        data.append({
            "url": url,
            "content": text
        })

        # 🔹 Extract ALL links first
        links = soup.find_all("a", href=True)

        valid_links = []

        for link in links:
            href = link["href"]

            # Accept both relative and absolute wiki links
            if "/wiki/" in href and ":" not in href:
                if href.startswith("/wiki/"):
                    full_url = "https://en.wikipedia.org" + href
                elif href.startswith("https://en.wikipedia.org/wiki/"):
                    full_url = href
                else:
                    continue

                valid_links.append(full_url)

        print("Valid links found:", len(valid_links))

        # 🔹 Add limited links to queue
        added = 0
        for full_url in valid_links:
            if full_url not in visited and full_url not in queue:
                queue.append(full_url)
                added += 1

            if added >= 15:   # limit per page
                break

        print("Queue size:", len(queue))

    except Exception as e:
        print("Error:", e)


# 🔹 Save data
df = pd.DataFrame(data)
df.to_csv("crawler_data.csv", index=False)

print("\nDone. Saved crawler_data.csv")