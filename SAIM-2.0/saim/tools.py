import json
import urllib.parse
import webbrowser
import platform
import subprocess
import requests
import wikipedia

TIMEOUT = 15

TOOL_DEFINITIONS = [
    {
        "type": "function",
        "name": "search_web",
        "description": "Search the web using Google or Bing and open the results page. Safari can be selected as the browser on macOS.",
        "parameters": {
            "type": "object",
            "properties": {
                "query": {"type": "string", "description": "What to search for."},
                "engine": {"type": "string", "enum": ["google", "bing"], "description": "Search provider."},
                "browser": {"type": "string", "enum": ["default", "safari"], "description": "Browser to open. Safari works on macOS."}
            },
            "required": ["query"],
            "additionalProperties": False
        },
        "strict": False
    },
    {
        "type": "function",
        "name": "get_weather",
        "description": "Get current weather conditions and today's forecast for a city or place.",
        "parameters": {
            "type": "object",
            "properties": {"location": {"type": "string"}},
            "required": ["location"],
            "additionalProperties": False
        },
        "strict": True
    },
    {
        "type": "function",
        "name": "wikipedia_summary",
        "description": "Find a concise Wikipedia summary of a topic.",
        "parameters": {
            "type": "object",
            "properties": {"topic": {"type": "string"}},
            "required": ["topic"],
            "additionalProperties": False
        },
        "strict": True
    },
    {
        "type": "function",
        "name": "open_website",
        "description": "Open a website URL in the user's default browser.",
        "parameters": {
            "type": "object",
            "properties": {"url": {"type": "string"}},
            "required": ["url"],
            "additionalProperties": False
        },
        "strict": True
    },
    {
        "type": "function",
        "name": "run_emergency_demo",
        "description": "Run a clearly simulated emergency practice scenario. This does not detect real disasters or contact emergency services.",
        "parameters": {
            "type": "object",
            "properties": {"scenario": {"type": "string", "enum": ["hurricane", "flood", "wildfire", "tornado"]}},
            "required": ["scenario"],
            "additionalProperties": False
        },
        "strict": True
    }
]

def _geocode(location: str):
    response = requests.get(
        "https://geocoding-api.open-meteo.com/v1/search",
        params={"name": location, "count": 1, "language": "en", "format": "json"},
        timeout=TIMEOUT,
    )
    response.raise_for_status()
    results = response.json().get("results", [])
    return results[0] if results else None

def get_weather(location: str):
    place = _geocode(location)
    if not place:
        return {"error": f"I couldn't find a location matching {location!r}."}
    response = requests.get(
        "https://api.open-meteo.com/v1/forecast",
        params={
            "latitude": place["latitude"],
            "longitude": place["longitude"],
            "current": "temperature_2m,relative_humidity_2m,apparent_temperature,precipitation,weather_code,wind_speed_10m",
            "daily": "temperature_2m_max,temperature_2m_min,precipitation_probability_max",
            "timezone": "auto",
            "forecast_days": 1,
        },
        timeout=TIMEOUT,
    )
    response.raise_for_status()
    data = response.json()
    current = data.get("current", {})
    daily = data.get("daily", {})
    return {
        "location": ", ".join(x for x in [place.get("name"), place.get("admin1"), place.get("country")] if x),
        "current": current,
        "today": {
            "high_c": daily.get("temperature_2m_max", [None])[0],
            "low_c": daily.get("temperature_2m_min", [None])[0],
            "precipitation_probability_percent": daily.get("precipitation_probability_max", [None])[0],
        },
        "units": data.get("current_units", {}),
        "source": "Open-Meteo",
    }

def search_web(query: str, engine="google", browser="default"):
    base = "https://www.google.com/search?q=" if engine == "google" else "https://www.bing.com/search?q="
    url = base + urllib.parse.quote_plus(query)
    system = platform.system()
    if browser == "safari" and system == "Darwin":
        subprocess.Popen(["open", "-a", "Safari", url])
        opened_with = "Safari"
    else:
        webbrowser.open(url)
        opened_with = "default browser" if browser == "default" else "default browser (Safari is only available on macOS)"
    return {"status": "opened", "query": query, "provider": engine, "browser": opened_with, "url": url}

def open_website(url: str):
    if not url.startswith(("https://", "http://")):
        url = "https://" + url
    opened = webbrowser.open(url)
    return {"status": "opened" if opened else "requested", "url": url}

def wikipedia_summary(topic: str):
    try:
        page = wikipedia.page(topic, auto_suggest=True, redirect=True)
        return {"title": page.title, "summary": page.summary[:3500], "url": page.url}
    except wikipedia.exceptions.DisambiguationError as exc:
        return {"error": "That topic has multiple meanings. Try one of these: " + ", ".join(exc.options[:8])}
    except wikipedia.exceptions.PageError:
        return {"error": f"No Wikipedia page found for {topic!r}."}

def run_emergency_demo(scenario: str):
    guidance = {
        "hurricane": [
            "SIMULATION ONLY: Monitor official National Weather Service and local emergency-management alerts.",
            "If officials issue an evacuation order, follow their designated routes and instructions.",
            "Prepare water, medications, important documents, charged devices, and a go-bag.",
            "Stay away from windows and never go outside during dangerous conditions."
        ],
        "flood": [
            "SIMULATION ONLY: Never walk, swim, or drive through floodwater.",
            "Move to higher ground if instructed and avoid basements in rapidly rising water.",
            "Follow local emergency-management instructions and road closures."
        ],
        "wildfire": [
            "SIMULATION ONLY: Follow evacuation orders immediately.",
            "Use routes designated by local authorities; conditions can change quickly.",
            "Keep windows closed if sheltering is officially advised and monitor official alerts."
        ],
        "tornado": [
            "SIMULATION ONLY: Move to a basement or small interior room on the lowest floor.",
            "Stay away from windows and protect your head and neck.",
            "Follow National Weather Service warnings and local emergency instructions."
        ]
    }
    return {"scenario": scenario, "label": "SIMULATED PRACTICE — NOT A LIVE ALERT", "steps": guidance[scenario]}

def execute_tool(name: str, args: dict):
    functions = {
        "search_web": search_web,
        "get_weather": get_weather,
        "wikipedia_summary": wikipedia_summary,
        "open_website": open_website,
        "run_emergency_demo": run_emergency_demo,
    }
    if name not in functions:
        raise ValueError(f"Unknown tool: {name}")
    return functions[name](**args)
