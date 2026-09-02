from genie.testbed import load
import urllib3

# Suppress self-signed certificate warnings if applicable
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

# Load the testbed topology file
testbed = load("testbed.yaml")
device = testbed.devices["DC1-CORE9k-001"]

# Connect using the 'rest' alias defined in the testbed
device.connect()

# Define RESTCONF headers for JSON output
headers = {
    "Accept": "application/yang-data+json",
    "Content-Type": "application/yang-data+json",
}

# Perform a GET request for interface details using IETF YANG model
response = device.get(
    "/restconf/data/ietf-interfaces:interfaces",
    headers=headers,
)

# Parse and display the returned JSON data
if response.status_code == 200:
    interface_data = response.json()
    print("Successfully retrieved interface information:")
    import pprint

    pprint.pprint(interface_data)
else:
    print(f"Failed to fetch data. Status Code: {response.status_code}")
