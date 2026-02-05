# actions/browser.py
import webbrowser

def open_url(url):
    # Auto-adds https if missing
    if not url.startswith("http"):
        url = "https://" + url
    webbrowser.open(url)
    return f"Accessing {url}."

def search_google(query):
    webbrowser.open(f"https://www.google.com/search?q={query}")
    return f"Searching database for {query}."

def search_youtube(query):
    webbrowser.open(f"https://www.youtube.com/results?search_query={query}")
    return f"Playing {query}."

def play_youtube(query):
    """Alias for search_youtube."""
    return search_youtube(query)
