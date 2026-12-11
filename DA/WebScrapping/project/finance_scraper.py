import requests
import pandas as pd
from bs4 import BeautifulSoup

url = "https://news.google.com/rss/search"

params = {
    "q": "finance",
    "hl": "en-IN",
    "gl": "IN",
    "ceid": "IN:en"
}

headers = {
    "User-Agent": "Mozilla/5.0"
}

response = requests.get(
    url,
    params=params,
    headers=headers,
    timeout=20
)

response.raise_for_status()


soup = BeautifulSoup(response.content, "xml")

print("Status Code:", response.status_code)
print(response.text[:500])

news_items = soup.find_all("item")

print("Total News Articles:", len(news_items))

for item in news_items[:5]:
    print("Title:", item.title.get_text(strip=True))
    print("Publication Date:", item.pubDate.get_text(strip=True))
    print("--------------------------------")
    
news_data = []

# Helper: find a tag by its local name
def get_tag_text(item, tag_names):
    for tag in item.find_all(True):
        if tag.name.split(":")[-1] in tag_names:
            return tag.get_text(" ", strip=True)

    return None

# 4. Extract news information
for item in news_items:

    title = get_tag_text(item, {"title"})
    author = get_tag_text(
        item, {"author", "creator"}
    )
    pub_date = get_tag_text(item, {"pubDate"})
    summary = get_tag_text(item, {"description"})
    publisher = get_tag_text(item, {"source"})
    link = get_tag_text(item, {"link"})

    # Clean HTML inside summary
    if summary:
        summary = BeautifulSoup(
            summary, "html.parser"
        ).get_text(" ", strip=True)

    news_data.append({
        "Title": title,
        "Author": author or "Not provided",
        "Publication_Date": pub_date,
        "Summary": summary,
        "Publisher": publisher,
        "Link": link
    })

# 5. Create DataFrame
df = pd.DataFrame(news_data)

# 6. Clean data
df["Title"] = df["Title"].fillna("").str.strip()
df["Summary"] = df["Summary"].fillna("").str.strip()
df["Author"] = df["Author"].fillna(
    "Not provided"
).str.strip()

df["Publication_Date"] = pd.to_datetime(
    df["Publication_Date"],
    errors="coerce",
    utc=True
)

# Remove empty titles and duplicate headlines
df = df[df["Title"] != ""]
df = df.drop_duplicates(subset=["Title"])

# 7. Display data
print("\nTotal Articles:", len(df))
print(df.head())

# 8. Save CSV
df.to_csv("finance_news.csv", index=False)

print("\nFinance news saved successfully!")



print("First 5 Records:")
print(df.head())

print("\nDataset Shape:")
print(df.shape)

print("\nDataset Information:")
print(df.info())

print("\nMissing Values:")
print(df.isnull().sum())

print("\nStatistical Summary:")
print(df.describe(include="all"))


publisher_count = df["Publisher"].fillna(
    "Unknown"
).value_counts()

print(publisher_count.head(10))


df["Publication_Day"] = (
    df["Publication_Date"].dt.date
)

daily_news = df["Publication_Day"].value_counts().sort_index()

print(daily_news)



df["Summary_Word_Count"] = (
    df["Summary"].fillna("").str.split().str.len()
)

print(df[["Title", "Summary_Word_Count"]].head())

print(
    "Average Summary Word Count:",
    df["Summary_Word_Count"].mean()
)