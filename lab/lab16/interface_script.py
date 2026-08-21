#!/usr/bin/env python3

"""To run this script:
export TARGET_DEVICE="csr1000v-1"
export TARGET_INTERFACE="GigabitEthernet2"
pyats run job interface_remediation_job.py
"""

# ==============================================================================
# 1. IMPORTS & LOGGING CONFIGURATION
# ==============================================================================
import logging
import re
import os
from pprint import pprint

# pyATS core framework modules for structured testing
from pyats import aetest
from pyats.log.utils import banner

# Unicon handles connection-level events and exceptions
from unicon.core import errors

# Genie libraries provide abstract device testbeds and data querying utilities
import argparse
from genie.testbed import load
from genie.utils import Dq

# Instantiate a global runtime logger to structure test suite outputs
global log
log = logging.getLogger(__name__)
log.level = logging.INFO


# ==============================================================================
# 2. COMMON SETUP (Runs once at start)
# ==============================================================================
class MyCommonSetup(aetest.CommonSetup):
    """
    Validates preconditions and parses environmental variables before tests execute.
    """

    @aetest.subsection
    def setup_device_parameters(self):
        """
        Extracts runtime parameters from OS environment variables and maps them
        to the global pyATS testbed object.
        """
        # Fetch the desired target device name and interface name from shell variables
        self.parent.parameters["target_device"] = os.environ.get("TARGET_DEVICE")
        self.parent.parameters["target_interface"] = os.environ.get("TARGET_INTERFACE")
        
        # Log target configuration details (Fixed inner quotes to avoid syntax string errors)
        log.info(f"Received target Device: '{self.parent.parameters['target_device']}', Intf: '{self.parent.parameters['target_interface']}'")

        # Extract the testbed object passed by the job/runner, then find the specific target device
        pyats_testbed = self.parent.parameters.get('pyats_testbed')
        self.parent.parameters["device"] = pyats_testbed.devices.get(self.parent.parameters["target_device"])


# ==============================================================================
# 3. TESTCASE: GATHER FACTS (Discovery & State Check)
# ==============================================================================
class GatherFacts(aetest.Testcase):
    """
    Connects to the specified target device and discovers current interface health.
    """

    @aetest.setup
    def connect(self):
        """
        Establishes an interactive connection (SSH/Telnet CLI session) to the network device.
        """
        self.device = self.parent.parameters["device"]
        log.info(banner(f"Connect to device '{self.device.name}'"))
        
        try:
            # Set log_stdout=False to suppress streaming full raw CLI scroll into standard out
            self.device.connect(log_stdout=False)
        except errors.ConnectionError:
            # Terminate testing immediately for this case if connectivity fails
            self.failed(f"Failed to establish connection to '{self.device.name}'")

    @aetest.test
    def gather_interface_logs(self):
        """
        Executes operational discovery commands and parses raw text into a Python dict.
        """
        self.target_device = self.parent.parameters["target_device"]
        self.target_interface = self.parent.parameters["target_interface"]
        self.intf_oper_status = None

        log.info(f"🩺 Investigating {self.target_interface} on {self.target_device}...")

        # Execute command and hand off the raw text string to Genie's abstraction parsers
        self.output = self.device.parse(f"show interfaces {self.target_interface}")
        log.info(f"Parsed Status: {self.output}")

        # Use Dictionary Query (Dq) to gracefully extract the 'oper_status' key regardless of schema nesting
        intf_status = Dq(self.output).get_values("oper_status")
        
        if intf_status:
            # Normalize to lowercase (e.g., 'up' or 'down') and pass to parent variables for cross-testcase access
            self.parent.parameters["intf_oper_status"] = intf_status[0].lower()
            
        log.info(f"Oper_status of {self.target_interface} on {self.target_device} is {self.parent.parameters['intf_oper_status']}")


# ==============================================================================
# 4. TESTCASE: REMEDIATION (Conditional Configuration Execution)
# ==============================================================================
class Remediation(aetest.Testcase):
    """
    Evaluates discovered operational telemetry and applies configuration updates if necessary.
    """

    @aetest.test
    def remediate_interface(self):
        """
        Enforces desired interface state; skips action if the interface is already functional.
        """
        # Pull parameters dynamically populated by the GatherFacts testcase
        self.intf_oper_status = self.parent.parameters['intf_oper_status']
        self.target_device = self.parent.parameters["target_device"]
        self.target_interface = self.parent.parameters["target_interface"]
        self.device = self.parent.parameters["device"]

        # Check if intervention is needed
        if self.intf_oper_status == 'up':
            # Gracefully skip remediation and record a 'Skipped' status in the test suite results
            self.skipped(f"✅ Interface {self.target_interface} is already up. Skipping configuration remediation.")
        else:
            log.info(f"⚠️  Interface {self.target_interface} is currently {self.intf_oper_status}. Sending 'no shutdown'...")
            
            # Formulate raw configuration strings targeting Cisco IOS/IOS-XE interactive config mode
            config_commands = [
                f"interface {self.target_interface}",
                "no shutdown"
            ]
            
            # Send the list directly; pyATS enters/exits configuration mode implicitly
            config_output = self.device.configure(config_commands)
            log.info(f"🔧 Configuration applied successfully:\n{config_output}")


# ==============================================================================
# 5. COMMON CLEANUP (Runs once at end)
# ==============================================================================
class CommonCleanup(aetest.CommonCleanup):
    """
    Tears down resources and runtime allocations cleanly, regardless of pass/fail outcome.
    """
    
    @aetest.subsection
    def disconnect_from_devices(self, pyats_testbed):
        """
        Gracefully tears down all device connections to avoid lingering VTY terminal lockouts.
        """
        log.info("Disconnecting from device...")
        device = self.parent.parameters["device"]
        
        if device.is_connected():
            # Drop connection timers to zero to speed up script exit phases
            device.settings.GRACEFUL_DISCONNECT_WAIT_SEC = 0
            device.settings.POST_DISCONNECT_WAIT_SEC = 0
            device.disconnect()


# ==============================================================================
# 6. LOCAL EXECUTION BLOCK
# ==============================================================================
if __name__ == '__main__':
    # Allows execution via direct interpreter invocation (e.g. `python script.py --testbed testbed.yaml`)
    parser = argparse.ArgumentParser()
    parser.add_argument('--testbed', dest='pyats_testbed', type=load)

    # Ignore unknown framework arguments passed dynamically by pyats run job managers
    args, unknown = parser.parse_known_args()

    # Pass the CLI parsed arguments down to start the test sequence engine
    aetest.main(**vars(args))
