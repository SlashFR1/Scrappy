import requests
from bs4 import BeautifulSoup

def scrape_custom_content(url, css_selector):
    try:
        headers = {'User-Agent': 'Mozilla/5.0 (compatible; Bot/1.0)'}
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()
        
        soup = BeautifulSoup(response.content, 'html.parser')
        elements = soup.select(css_selector)
        
        results = [el.get_text(strip=True) for el in elements]
        return {"source": url, "count": len(results), "data": results}
        
    except Exception as e:
        return {"error": str(e)}