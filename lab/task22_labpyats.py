# Learn to use Pcall to run commands concurrently on multiple devices in a testbed.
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

# 3. Call your devices concurrently using pcall
devices = list(testbed.devices.values())
pcall(run_command, device=devices)
#for device in devices:
#    run_command(device)
