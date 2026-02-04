import requests
from bs4 import BeautifulSoup

print("===================================")
print("        MONG AI TERMINAL           ")
print("  Ketik pertanyaan, 'exit' untuk keluar")
print("===================================\n")

while True:
    query = input("Kamu: ")
    if query.lower() == "exit":
        break

    print("\nMONG mencari jawaban...\n")

    url = "https://duckduckgo.com/html/"
    params = {"q": query}
    headers = {"User-Agent": "Mozilla/5.0"}

    try:
        r = requests.post(url, data=params, headers=headers, verify="/data/data/com.termux/files/usr/etc/tls/cert.pem")
        soup = BeautifulSoup(r.text, "html.parser")
        results = soup.select(".result__body")

        if not results:
            print("MONG: Tidak menemukan hasil.\n")
            continue

        for i, res in enumerate(results[:3], 1):
            title = res.select_one(".result__title").get_text(strip=True)
            snippet = res.select_one(".result__snippet").get_text(strip=True)
            print(f"{i}. {title}")
            print(snippet)
            print("-" * 40)

    except Exception as e:
        print("MONG: Terjadi kesalahan saat mencari jawaban.")
        print("Error:", e)
        print("-" * 40)
