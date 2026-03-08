import webbrowser
import requests
from bs4 import BeautifulSoup

def search_web(query: str) -> str:
    """Search the web and return top results."""
    try:
        headers = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"}
        url = f"https://duckduckgo.com/html/?q={query.replace(' ', '+')}"
        response = requests.get(url, headers=headers, timeout=5)
        soup = BeautifulSoup(response.text, 'html.parser')

        results = []
        for result in soup.find_all('a', class_='result__a')[:3]:
            text = result.get_text(strip=True)
            if text:
                results.append(f"• {text}")

        if results:
            return "Here's what I found:\n" + "\n".join(results)
        else:
            # Open browser as fallback
            webbrowser.open(f"https://www.google.com/search?q={query.replace(' ', '+')}")
            return f"Opening Google search for: {query}"

    except Exception:
        webbrowser.open(f"https://www.google.com/search?q={query.replace(' ', '+')}")
        return f"Opening Google search for: {query}"

def open_google(query: str):
    """Open Google search in browser."""
    webbrowser.open(f"https://www.google.com/search?q={query.replace(' ', '+')}")
