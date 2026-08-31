#!/usr/bin/env python3

# To get a logger for the script
import logging

# Import of PyATS library
from pyats import aetest
from pyats.log.utils import banner

# To handle errors with connections to devices
from unicon.core import errors

import argparse
from genie.testbed import load

# Get your logger for your script
global log
log = logging.getLogger(__name__)
log.setLevel(logging.INFO)


class common_setup(aetest.CommonSetup):
    @aetest.subsection
    def establish_connections(self, pyats_testbed):
        device_list = []
        # Load all devices from testbed file and try to connect to them
        for device in pyats_testbed.devices.values():
          if device.os == 'iosxe' or device.os == 'nxos':
            log.info(banner(f"Connect to device '{device.name}'"))
            try:
                device.connect(log_stdout=False)
            except errors.ConnectionError:
                self.failed(f"Failed to establish "
                            f"connection to '{device.name}'")
            device_list.append(device)
        # Pass list of devices to testcases
        self.parent.parameters.update(dev=device_list)

class MyTestcase(aetest.Testcase):
    """Validates interface operational states across network devices."""

    @aetest.setup
    def prepare_testcase(self):
        """Optional: Setup tasks unique to this specific Testcase."""
        log.info("Preparing environment specifically for MyTestcase")

    @aetest.test
    def verify_something(self, pyats_testbed):
        """The actual test method. You can have multiple test methods per class."""
        for device in self.parent.parameters['dev']:
            log.info(f"Checking something on {device.name}")

    @aetest.cleanup
    def clean_testcase(self):
        """Optional: Cleanup tasks unique to this specific Testcase."""
        log.info("Cleaning up environment for MyTestcase")

class CommonCleanup(aetest.CommonCleanup):
    @aetest.subsection
    def disconnect_from_devices(self, pyats_testbed):
        """Gracefully tears down all device connections regardless of test results."""
        log.info("Disconnecting from all testbed devices...")
        for device in self.parent.parameters['dev']:
            if device.is_connected():
                log.info(f"Disconnecting from {device.name}")
                device.settings.GRACEFUL_DISCONNECT_WAIT_SEC = 0
                device.settings.POST_DISCONNECT_WAIT_SEC = 0
                device.disconnect()

if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--testbed', dest='pyats_testbed',
                        type=load)

    args, unknown = parser.parse_known_args()

    aetest.main(**vars(args))
