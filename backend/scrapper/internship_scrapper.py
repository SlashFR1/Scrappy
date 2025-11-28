from .driver_utils import get_chrome_driver
from selenium.webdriver.common.by import By
import time

def scrape_internships(domain):
    

    driver = get_chrome_driver()
    results = []
    
    try:
        # Exemple simplifié (Attention: les sites comme Indeed bloquent souvent les scrapers)
        # On simule une recherche sur un site fictif ou générique pour l'exemple
        # url = f"https://example-jobs.com/search?q={keywords}&l={location}"
        
        # Pour tester que ça marche, on va sur une page statique simple
        driver.get("https://pypi.org/search/?q=" + keywords)
        time.sleep(2) # Attendre le JS éventuel
        
        # On récupère les titres (exemple adapté à PyPI pour tester)
        elements = driver.find_elements(By.CLASS_NAME, "package-snippet__title")
        
        for el in elements[:5]: # Top 5
            results.append(el.text)
            
        return {"status": "success", "jobs_found": results}

    except Exception as e:
        return {"status": "error", "message": str(e)}
        
    finally:
        driver.quit() # Très important : fermer le navigateur