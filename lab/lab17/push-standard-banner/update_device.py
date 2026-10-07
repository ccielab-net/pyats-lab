import os
import yaml
from genie.testbed import load

def main():
    # Read pipeline variables
    username = os.getenv('PYATS_USERNAME')
    password = os.getenv('PYATS_PASSWORD')
    
    if not username or not password:
        raise ValueError("Pipeline Error: PYATS_USERNAME or PYATS_PASSWORD is not set.")

    # Read standard banner
    with open('standard-banner.yaml', 'r') as f:
        banner_data = yaml.safe_load(f)
    
    banner_text = banner_data.get('banner_text', '')
    if not banner_text:
        raise ValueError("Error: standard-banner.yaml is missing 'banner_text'.")

    # Load testbed inventory (assumes testbed.yaml is in your repository root)
    testbed = load('testbed.yaml')
    
    for device_name, device in testbed.devices.items():
        if device.os == 'iosxr':
            # Dynamically inject credentials from variables
            device.credentials['default'] = {
                'username': username,
                'password': password
            }
            
            print(f"Connecting to {device_name}...")
            try:
                device.connect(log_stdout=False)
                
                # Format delimiter matching for Cisco IOS-XR banners
                config_commands = [
                    "banner motd ^",
                    banner_text.strip(),
                    "^"
                ]
                
                print(f"Pushing banner standard to {device_name}...")
                device.configure(config_commands)
                device.disconnect()
                print(f"Success: Updated {device_name}\n")
            except Exception as e:
                print(f"Failure: Could not update {device_name}. Reason: {e}\n")

if __name__ == '__main__':
    main()
