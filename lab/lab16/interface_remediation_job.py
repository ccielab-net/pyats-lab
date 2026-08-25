"""To run this script:
export TARGET_DEVICE="P1"
export TARGET_INTERFACE="GigabitEthernet0/0/0/0"
pyats run job interface_remediation_job.py
"""

import os
from ats.easypy import run
from genie.testbed import load

def main():
    # Find the location of the script in relation to the job file
    testscript = 'interface_script.py'
    testbed = load('~/pyats-lab/testbed.yaml')

    # Execute the testscript
    run(testscript=testscript, pyats_testbed = testbed)
