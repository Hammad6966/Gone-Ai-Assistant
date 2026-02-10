# actions/browser.py
import webbrowser
import subprocess
import os

def open_url(url, use_chrome=False):
    # Auto-adds https if missing
    if not url.startswith("http"):
        url = "https://" + url
    if use_chrome:
        # Open in Chrome specifically
        try:
            subprocess.Popen(['start', 'chrome', url], shell=True)
        except:
            webbrowser.open(url)
    else:
        webbrowser.open(url)
    return f"Accessing {url}."

def search_google(query):
    webbrowser.open(f"https://www.google.com/search?q={query}")
    return f"Searching database for {query}."

def search_youtube(query):
    url = f"https://www.youtube.com/results?search_query={query}"
    # Open YouTube in Chrome specifically
    try:
        subprocess.Popen(['start', 'chrome', url], shell=True)
    except:
        webbrowser.open(url)
    return f"Playing {query}."

def play_youtube(query):
    """Alias for search_youtube."""
    return search_youtube(query)
