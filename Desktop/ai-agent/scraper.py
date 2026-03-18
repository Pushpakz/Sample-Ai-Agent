import requests
from bs4 import BeautifulSoup

def get_software_info(query):
    url = f"https://www.google.com/search?q={query}+software"
    
    headers = {
        "User-Agent": "Mozilla/5.0"
    }

    response = requests.get(url, headers=headers)
    soup = BeautifulSoup(response.text, "html.parser")

    results = []
    for g in soup.select('div.BNeawe'):
        results.append(g.text)

    return " ".join(results[:5])