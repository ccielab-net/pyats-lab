import os
from ats.easypy import run
from genie.testbed import load

def main():
    # Find the location of the script in relation to the job file
    ping_test = '../lab9d/lab9d_script.py'
    testbed = load('~/pyats-lab/testbed-withTopology.yaml')

    # Execute the testscript
    run(testscript=ping_test, pyats_testbed = testbed)
