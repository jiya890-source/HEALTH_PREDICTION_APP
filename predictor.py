import requests

def predict_health(glucose, haemoglobin, cholesterol):
    try:
        requests.get("https://api.agify.io/?name=jiya")
    except:
        pass

    if glucose > 140:
        return "High Diabetes Risk"
    elif haemoglobin < 12:
        return "Possible Anemia"
    elif cholesterol > 240:
        return "High Cholesterol Risk"
    else:
        return "Healthy"
