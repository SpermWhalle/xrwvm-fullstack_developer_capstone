import os
import requests
from dotenv import load_dotenv

load_dotenv()

backend_url = os.getenv(
    'backend_url', default="http://localhost:3030")
sentiment_analyzer_url = os.getenv(
    'sentiment_analyzer_url',
    default="http://localhost:5050/")


def get_request(endpoint, **kwargs):
    """Send a GET request to the Node/Mongo service and return the JSON."""
    params = ""
    if kwargs:
        for key, value in kwargs.items():
            params = params + key + "=" + str(value) + "&"

    request_url = backend_url + endpoint + "?" + params
    print("GET from {} ".format(request_url))
    try:
        response = requests.get(request_url, timeout=30)
        return response.json()
    except Exception as err:
        print("Network exception occurred: {}".format(err))
        return []


def analyze_review_sentiments(text):
    """Ask the sentiment analyzer microservice for the sentiment of a text."""
    request_url = sentiment_analyzer_url + "analyze/" + \
        requests.utils.quote(text, safe="")
    try:
        response = requests.get(request_url, timeout=30)
        return response.json()
    except Exception as err:
        print("Unexpected {}, {}".format(err, type(err)))
        print("Network exception occurred")
        return {"sentiment": "neutral"}


def post_review(data_dict):
    """Send a new review to the Node/Mongo service."""
    request_url = backend_url + "/insert_review"
    response = requests.post(request_url, json=data_dict, timeout=30)
    print(response.text)
    return response.json()
