import webbrowser
from youtubesearchpython import VideosSearch

def play_youtube(query: str) -> str:
    """Search YouTube and open the top result."""
    try:
        search = VideosSearch(query, limit=1)
        result = search.result()
        if result and result.get('result'):
            video = result['result'][0]
            url = video['link']
            title = video['title']
            webbrowser.open(url)
            return f"▶ Playing: {title}"
        else:
            # Fallback: open YouTube search directly
            search_url = f"https://www.youtube.com/results?search_query={query.replace(' ', '+')}"
            webbrowser.open(search_url)
            return f"▶ Searching YouTube for: {query}"
    except Exception as e:
        # Fallback
        search_url = f"https://www.youtube.com/results?search_query={query.replace(' ', '+')}"
        webbrowser.open(search_url)
        return f"▶ Opening YouTube for: {query}"
