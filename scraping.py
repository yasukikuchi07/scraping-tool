import requests
from bs4 import BeautifulSoup
import pandas as pd
from urllib.parse import urljoin

# ① URL（例：ニュースサイトなど）
url = "https://example.com"

# ② HTML取得（エラー対策付き）
try:
    response = requests.get(url, timeout=10)
    response.raise_for_status()
    response.encoding = response.apparent_encoding  # 文字化け対策
except Exception as e:
    print("ページの取得に失敗しました:", e)
    exit()

# ③ 解析
soup = BeautifulSoup(response.text, "html.parser")

# ④ データ抽出（例：タイトルとリンク）
titles = []
links = []

for item in soup.find_all("a"):
    title = item.get_text(strip=True)
    link = item.get("href")

    # 不要データ除外
    if not title or not link:
        continue

    # 相対URL → 絶対URLに変換
    link = urljoin(url, link)

    titles.append(title)
    links.append(link)

# ⑤ データ整形
df = pd.DataFrame({
    "タイトル": titles,
    "リンク": links
})

# ⑥ Excel出力
df.to_excel("output.xlsx", index=False)

print("Excel出力完了！")