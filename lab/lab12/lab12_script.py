import argparse
from genie.testbed import load
from pyats.async_ import pcall
from unicon.core.errors import SubCommandFailure

# 1. Parse the command line --testbed flag
parser = argparse.ArgumentParser()
parser.add_argument('--testbed', dest='testbed_file', required=True, help='Path to testbed YAML')
args = parser.parse_args()

# 2. Dynamically load the testbed file from the flag input
testbed = load(args.testbed_file)

# 3. Define the configuration commands
config_commands = """
terface Loopback0
 description configured via pyATS Automation
"""

def config_device(device):
    # Push the configuration

    if device.os == 'iosxr':
        # Connect to the device
        device.connect(init=['cli'], log_stdout=False)

        try:
            device.configure(config_commands)
            print(f"Description applied successfully on {device.name}.")
        except SubCommandFailure as e:
            print(f"Configuration failed on {device.name}: {e}")

# 4. Call devices concurrently using pcall
devices = list(testbed.devices.values())
pcall(config_device, device=devices)
