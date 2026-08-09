# Make configuration changes to all devices in the testbed concurrently using pyATS Genie and pcall.
import argparse
from genie.testbed import load
from pyats.async_ import pcall

# 1. Parse the command line --testbed flag
parser = argparse.ArgumentParser()
parser.add_argument('--testbed', dest='testbed_file', required=True, help='Path to testbed YAML')
args = parser.parse_args()

# 2. Dynamically load the testbed file from the flag input
testbed = load(args.testbed_file)

# Dummy worker function
def run_command(device):
    device.connect(log_stdout=False)
    command_output = device.execute('show clock')
    print(command_output)

def config_command(device):
    # Connect to the device
    device.connect(init=['cli'], log_stdout=False)

    # Configure the interface description
    if device.os == 'iosxe':
        intf = device.interfaces['GigabitEthernet1']

        # Set the description
        intf.description = 'Configured via pyATS Genie'

        # Generate and apply the configuration
        intf.build_config()


# 3. Call your devices concurrently using pcall
devices = list(testbed.devices.values())
pcall(config_command, device=devices)
