import requests
from bs4 import BeautifulSoup
import pandas as pd
from urllib.parse import urljoin, quote

# ① 検索キーワード
keyword = "ノートパソコン"
encoded_keyword = quote(keyword)

# ② 何ページ巡回するか
max_page = 5

# ③ Yahooショッピングは User-Agent が必須
headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/123.0 Safari/537.36"
}

products = []
prices = []
links = []

for page in range(max_page):
    start = page * 50 + 1
    url = f"https://shopping.yahoo.co.jp/search?p={encoded_keyword}&b={start}"
    print(f"取得中: {url}")

    try:
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()
        response.encoding = response.apparent_encoding
    except Exception as e:
        print("ページの取得に失敗:", e)
        continue

    soup = BeautifulSoup(response.text, "html.parser")

    # ④ 商品名・価格・リンクを抽出
    for item in soup.select(".LoopList__item"):
        name_tag = item.select_one(".LoopList__title")
        price_tag = item.select_one(".LoopList__price")
        link_tag = item.select_one("a")

        if not name_tag or not price_tag or not link_tag:
            continue

        name = name_tag.get_text(strip=True)
        price = price_tag.get_text(strip=True)
        href = link_tag.get("href")
        full_url = urljoin(url, href)

        products.append(name)
        prices.append(price)
        links.append(full_url)

# ⑤ pandasで表にする
df = pd.DataFrame({
    "商品名": products,
    "価格": prices,
    "リンク": links
})

# ⑥ Excelに出力
df.to_excel("product_list.xlsx", index=False)

print("Excel 出力完了！ → product_list.xlsx")