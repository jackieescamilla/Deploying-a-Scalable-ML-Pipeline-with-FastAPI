import json

import requests

# Send a GET request
r = requests.get("http://127.0.0.1:8000", timeout=30)

# Print the status code and welcome message
print(f"Status Code: {r.status_code}")
print(f"Result: {r.json()['message']}")

data = {
    "age": 37,
    "workclass": "Private",
    "fnlgt": 178356,
    "education": "HS-grad",
    "education-num": 10,
    "marital-status": "Married-civ-spouse",
    "occupation": "Prof-specialty",
    "relationship": "Husband",
    "race": "White",
    "sex": "Male",
    "capital-gain": 0,
    "capital-loss": 0,
    "hours-per-week": 40,
    "native-country": "United-States",
}

# Send a POST request
r = requests.post(
    "http://127.0.0.1:8000/data/",
    data=json.dumps(data),
    headers={"Content-Type": "application/json"},
    timeout=30,
)

# Print the status code and prediction
print(f"Status Code: {r.status_code}")
print(f"Result: {r.json()['result']}")
