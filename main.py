import requests
import json

def test_api(url, query_params=None):
    try:
        response = requests.get(url, params=query_params)
        response.raise_for_status()  # Raise an error for bad responses
        print("API Response:", json.dumps(response.json(), indent=4))
        return response.json()
    except requests.exceptions.RequestException as e:
        print(f"An error occurred: {e}")
        return None
    
test_api("https://www.capgemini.com/wp-json/macs/v1/jobs", query_params={"query": "security", "size": 5})