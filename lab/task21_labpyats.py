#!/usr/bin/env python3
# Learn to use Dq to parse the output of show inventory command.

# To get a logger for the script
import logging

from pyats import aetest
from pyats.log.utils import banner

# To handle errors with connections to devices
from unicon.core import errors

import argparse
from genie.testbed import load
from genie.utils import Dq

# Get your logger for your script
global log
log = logging.getLogger(__name__)
log.level = logging.INFO

# SNs that has to be changed to the actual:
contract_sn = ['9AQHSSAS8AU', '9Q3YV06WJ71', '9IFUH4GPSGL']


class MyCommonSetup(aetest.CommonSetup):
    """
    CommonSetup class to prepare for testcases
    Establishes connections to all devices in testbed
    """

    @aetest.subsection
    def establish_connections(self, pyats_testbed):
        """
        Establishes connections to all devices in testbed
        :param testbed:
        :return:
        """

        device_list = []
        for device in pyats_testbed.devices.values():
            log.info(banner(f"Connect to device '{device.name}'"))
            try:
                device.connect(log_stdout=False)
            except errors.ConnectionError:
                self.failed(f"Failed to establish "
                            f"connection to '{device.name}'")
            device_list.append(device)
        # Pass list of devices to testcases
        self.parent.parameters.update(dev=device_list)


class Inventory(aetest.Testcase):
    """
    Inventory Testcase - extract Serial numbers information from devices
    Verify that all SNs are covered by service contract (exist in contract_sn)
    """

    @aetest.setup
    def setup(self):
        """
        Get list of all devices in testbed and
        run inventory testcase for each device
        :return:
        """

        devices = self.parent.parameters['dev']
        aetest.loop.mark(self.inventory, device=devices)

    @aetest.test
    def inventory(self, device):
        """
        Verify that all SNs are covered by
        service contract (exist in contract_sn)
        :return:
        """

        if device.os == 'iosxe':

            out = device.parse('show inventory')
            if Dq(out).contains('CSR1000V'):
                chassis_sn = Dq(out).contains('CSR1000V').get_values('sn', 0)
            elif Dq(out).contains('C8000V'):
                chassis_sn = Dq(out).contains('C8000V').get_values('sn', 0)

            if chassis_sn not in contract_sn:
                self.failed(f'{chassis_sn} is not covered by contract')
            else:
                pass

        elif device.os == 'nxos':

            out = device.parse('show inventory')
            chassis_sn = Dq(out).contains('Chassis').get_values('serial_number', 0)

            if chassis_sn not in contract_sn:
                self.failed(f'{chassis_sn} is not covered by contract')
            else:
                pass


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--testbed', dest='pyats_testbed',
                        type=load)

    args, unknown = parser.parse_known_args()

    aetest.main(**vars(args))
