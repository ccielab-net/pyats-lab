import os
from ats.easypy import run
from genie.testbed import load

def main():
    # Find the location of the script in relation to the job file
    testscript = 'interface_script.py'
    testbed = load('~/pyats-lab/testbed-withTopology.yaml')

    # Execute the testscript
    run(testscript=testscript, pyats_testbed = testbed)
