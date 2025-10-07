import urllib.request
import json
from urllib.parse import quote

def fetch_celebrity_facts(celebrity_name):
    """
    Fetch facts about a celebrity from Wikipedia's API.
    Args:
        celebrity_name (str): Name of the celebrity (e.g., "Tom Hanks").
    Returns:
        str: Summary facts or an error message.
    """
    if not celebrity_name:
        return "Please provide a valid celebrity name."
    
    # Format the name for Wikipedia URL (handle spaces and special characters)
    formatted_name = quote(celebrity_name.strip().replace(" ", "_"))
    url = f"https://en.wikipedia.org/api/rest_v1/page/summary/{formatted_name}"
    
    # Define headers with User-Agent to comply with Wikipedia's policy
    headers = {
        'User-Agent': 'CelebrityFactsBot/1.0 (https://github.com/yourusername; your.email@example.com)'
    }
    
    try:
        # Create request with headers
        req = urllib.request.Request(url, headers=headers)
        # Make the API request
        with urllib.request.urlopen(req) as response:
            # Read and parse JSON
            data = json.loads(response.read().decode())
            # Return the summary or a fallback message
            return data.get('extract', "No summary available for this celebrity.")
    except urllib.error.HTTPError as e:
        if e.code == 404:
            return "Sorry, no information found for this celebrity."
        elif e.code == 403:
            return "Access forbidden (403). This may be due to rate limiting or server restrictions. Try again later."
        return f"Error fetching data: HTTP Error {e.code}"
    except urllib.error.URLError:
        return "Network error: Please check your internet connection."
    except Exception as e:
        return f"An unexpected error occurred: {str(e)}"