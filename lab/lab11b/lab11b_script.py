import time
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
def run_command(device, cmd):
    print("CMD",device,cmd)
    device.connect(log_stdout=False)
    command_output = device.execute(cmd)
    print(command_output)
    time.sleep(5)

# 3. Call your devices concurrently using pcall
devices = list(testbed.devices.values())

# 4a. Run through all devices in parallel
print('\n\n--- Run through all devices in parallel ---')
arguments = {'cmd': ['show clock'] * len(devices) }
pcall(run_command, device=devices, **arguments)

# 4b. Run throught each device sequentially
print('\n\n--- Run throught each device sequentially ---')
arguments = {'cmd': ['show clock']}
for device in devices:
    run_command(device, **arguments)

