from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options

def get_chrome_driver():
    """Configure et retourne une instance de driver Chrome optimisée pour Docker."""
    chrome_options = Options()
    chrome_options.add_argument("--headless")  # Pas d'interface graphique (obligatoire en Docker)
    chrome_options.add_argument("--no-sandbox")
    chrome_options.add_argument("--disable-dev-shm-usage")
    chrome_options.add_argument("--disable-gpu")
    chrome_options.add_argument("--window-size=1920,1080")
    
    # Ces options aident à éviter d'être détecté comme un bot basique
    chrome_options.add_argument("user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36")

    # En Docker, le driver est installé dans le PATH, pas besoin de path spécifique
    service = Service() 
    
    driver = webdriver.Chrome(service=service, options=chrome_options)
    return driver