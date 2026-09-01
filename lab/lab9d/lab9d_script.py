#!/usr/bin/env python3

# To get a logger for the script
import logging
import re

# To filter management networks from ping testcases
from ipaddress import IPv4Network

from pyats import aetest
from pyats.log.utils import banner

# To handle errors with connections to devices
from unicon.core import errors

import argparse
from genie.testbed import load

# Get your logger for your script
global log
log = logging.getLogger(__name__)
log.level = logging.INFO

# Management network IP range
mgmt_net = IPv4Network('10.10.202.0/24')


class MyCommonSetup(aetest.CommonSetup):
    """
    CommonSetup class to prepare for testcases
    Establishes connections to all devices in testbed
    """

    @aetest.subsection
    def establish_connections(self):
        """
        Establishes connections to all devices in testbed
        :param testbed:
        :return:
        """
        pyats_testbed = self.parent.parameters.get('pyats_testbed')
        self.parent.parameters['testbed'] = pyats_testbed
        for device in pyats_testbed.devices.values():
          if device.name == 'P1' or device.name == 'P2':
            log.info(banner(
                f"Connect to device '{device.name}'"))
            try:
                device.connect(log_stdout=True)
#                device.connect(log_stdout=False)
            except errors.ConnectionError:
                self.failed(f"Failed to establish "
                            f"connection to '{device.name}'")


class PingTestcase(aetest.Testcase):
    """
    PingTestcase - find links between P1 device and P2
    Extract IP addresses from both ends of each link
    Run ping command for each extracted IP address from P1 and P2
    """

    @aetest.setup
    def setup(self):
        """
        Extract IP addresses from both ends of each link
        Between P1 device and P2
        """

        # list to store all IPs from topology
        dest_ips = []

        p1 = self.parent.parameters['testbed'].devices['P1']
        p2 = self.parent.parameters['testbed'].devices['P2']

        # Find links between P1 device and P2
        links = p1.find_links(p2)

        for link in links:
            # process each link between devices

            for link_iface in link.interfaces:
                # process each interface (side) of the
                # link and extract IP address from it

                dest_ip = link_iface.ipv4.ip

                # Check that destination IP is not from management IP range
                if dest_ip not in mgmt_net:
                    log.info(f'{link_iface.name}:{link_iface.ipv4.ip}')
                    dest_ips.append(link_iface.ipv4.ip)
                else:
                    log.info(f'Skipping link_iface {link_iface.name} '
                             f'from management subnet')

        log.info(f'Collected following IP addresses: {dest_ips}')

        # run ping testcase for each collected dest_ips

        aetest.loop.mark(self.ping, dest_ip=dest_ips)

    @aetest.test
    def ping(self, dest_ip):
        """
        Run ping command for each IP address (dest_ip) from P1 and P2
        Parse collected output to generate result of test

        Sending 5, 100-byte ICMP Echos to 1.100.7.2 timeout is 2 seconds:
        !!!!!
        Success rate is 100 percent (5/5), round-trip min/avg/max = 4/4/6 ms
        """

        p1 = self.parent.parameters['testbed'].devices['P1']

        try:
            result = p1.ping(dest_ip)
        except Exception as e:
            self.failed(f'Ping from {p1.name}->{dest_ip} failed: {e}')
        else:
            match = re.search(r"Success rate is (\d+) percent", result)
            success_rate = int(match.group(1))

            if int(success_rate) >= 80:
                self.passed(f'Ping success rate {success_rate}%')
            else:
                self.failed(f'Ping success rate {success_rate}%')


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--testbed', dest='pyats_testbed',
                        type=load)

    args, unknown = parser.parse_known_args()

    aetest.main(**vars(args))
