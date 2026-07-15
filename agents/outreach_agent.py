import requests

# SEND DATA TO n8n

def send_to_n8n(name, symptoms, urgency, phone):

    try:

        response = requests.post(

            "http://localhost:5678/webhook-test/emergency-alert",

            json={
                "name": name,
                "symptoms": symptoms,
                "urgency": urgency,
                "phone": phone
            },

            timeout=5
        )

        print("n8n Status:", response.status_code)

    except requests.exceptions.RequestException as e:

        print("n8n Error:", e)


# SEND SLACK ALERT

def send_slack_alert(name, symptoms, urgency, phone):

    webhook_url = "YOUR_NEW_SLACK_WEBHOOK"

    message = {

        "text":

        f"🚨 Emergency Patient Detected\n\n"

        f"Name: {name}\n"

        f"Symptoms: {symptoms}\n"

        f"Urgency: {urgency}\n"

        f"Phone: {phone}"
    }

    try:

        response = requests.post(
            webhook_url,
            json=message,
            timeout=5
        )

        print("Slack Status:", response.status_code)

    except requests.exceptions.RequestException as e:

        print("Slack Error:", e)