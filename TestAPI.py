import requests

# -------------------------
# Config
# -------------------------
api_key = "1D9ED427-9CB7-4D8E-A4E2-3BD81EE421C8"
ticket_id = "32116"

# Base URL for ServiceDesk Plus API
url = "http://apbiphap17:8062/sdpapi/request"

# Minimal JSON payload to get a single ticket
payload = {
    "operation": "GET_REQUEST",
    "requestid": ticket_id
}

headers = {
    "TECHNICIAN_KEY": api_key,
    "Content-Type": "application/json"
}

# -------------------------
# Make the POST request
# -------------------------
response = requests.post(url, json=payload, headers=headers)

# -------------------------
# Display results
# -------------------------
print("Status Code:", response.status_code)
try:
    print("Response JSON:", response.json())
except Exception:
    print("Response Text:", response.text)
