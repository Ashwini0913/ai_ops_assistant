import requests

def executor_agent(query: str):
    # API 1: Predict age
    age_response = requests.get(
        "https://api.agify.io",
        params={"name": query}
    ).json()

    # API 2: Predict gender
    gender_response = requests.get(
        "https://api.genderize.io",
        params={"name": query}
    ).json()

    return {
        "age_prediction": age_response,
        "gender_prediction": gender_response
    }
