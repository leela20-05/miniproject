import joblib

from utils.features import extract_url_features

model = joblib.load("phishing_model.pkl")


def predict_url(url):

    features = extract_url_features(url)

    probability = model.predict_proba([features])[0][1]

    risk = round(probability * 100, 2)

    if risk < 40:
        status = "SAFE"

    elif risk < 70:
        status = "PHISHING"

    else:
        status = "HIGH-RISK"

    return {
        "url": url,
        "risk_percentage": risk,
        "status": status
    }


if __name__ == "__main__":
    print(
        predict_url(
            "https://secure-paypal-login.com"
        )
    )