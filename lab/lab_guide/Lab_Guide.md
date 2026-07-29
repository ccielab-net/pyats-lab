# Automated Testing for Your Network

# Learning Objectives

During this lab, you will get hands-on experience with pyATS which is a
vendor-agnostic suite of libraries for Python. You will learn how to
build your automated tests, using those frameworks.

pyATS opens a wide variety of opportunities and soon you will see it's
not hard to start using them.

During this lab, we will show you real-world examples that you can use
to start implementing the automation of tests in your network.

Upon successful completion of this lab, you will be able to:

1.  Create a testbed file.

2.  Understand the main capabilities of pyATS suites.

3.  Start writing automated tests for your network.

Throughout this lab you will work with and learn the following features
and concepts:

1.  pyATS testbed file

2.  pyATS shell

3.  Device.connect() and Device.execute() methods

4.  pyATS test script structure

5.  pyATS testcases

6.  Logging in pyATS

7.  pyATS Parse

8.  pyATS Learn

9.  find_links method to find all the links between devices.

10. pyATS Run

11. pyATS job file

12. pyATS Log Viewer

# Scenario

**Imagine the following situation is happening:**

Josh was awakened by an early call today. Something broke again after
his night work.

Josh realized that it couldn\'t go on like this, and the thought came to
him that if he could learn to automatically test his network before and
after work, his life would become happier.

He would feel calmer, more cheerful and he would have had time for a cup
of coffee.

This lab guide fell into his hands and began to study it. Let's start
with Josh!

![Figure 1: Josh\'s Adventure
Today](./Lab_Guide-images/media/image2.png)


This lab includes a CML server on which simulation of the lab network
will be running.

All lab tasks will be done from the jumpbox (a Ubuntu machine).

# Network Diagram

Put network Diagram here.

# Equipment Details

| Hostname | Credentials | IP address | Connection protocol |
| ---------- | ---------- | ---------- | ---------- |
| jumpbox   | Username: cisco<br>Password: cisco | 10.10.10.27 | SSH   |
| csr1000v-1     | Username: cisco<br>Password: cisco       | 192.168.1.201       | SSH             |
| cat8000v-1     | Username: cisco<br>Password: cisco       | 192.168.1.202       | SSH             |
| nx-osv-1     | Username: admin<br>Password: admin       | 192.168.1.203       | SSH             |

# Get Started ?

Describe how student access the lab.

Proceed with **Scenario 1**.

## Scenario 1. Exploring the Lab Structure

Value Proposition: Understand the tools used in the lab and the lab's
structure.

### Steps

1.  Connect to the jumpbox

    ```shell
    ssh cisco@10.10.10.27  # jumpbox IP
    cisco@jumpbox:~$ 
    ```

2.  Change to the directory that contains the lab files:
    ```shell
    cisco@jumpbox:~$ cd ~/pyats-intro-lab
    cisco@jumpbox:~/pyats-intro-lab$ 
    ```

3.  Ubuntu will run on our jumpbox 

    Throughout the lab, you will be working from a virtual environment. The virtual environment provides the following major advantages over running Python scripts globally:

    **Project Isolation**: Avoids installing Python packages globally which could break system tools or other projects.

    **Dependency Management**: Makes the project self-contained and reproducible by capturing all package dependencies in a requirements file.

    Cisco recommends that you run pyATS scripts from the virtual environment. The keyword `(pyats)` at the beginning of each line indicates that you are working from a virtual environment.

    Activate the pyats virtual environment
    ```shell
    cisco@jumpbox:~/pyats-intro-lab$ . pyats/bin/activate
    (pyats) cisco@jumpbox:~/pyats-intro-lab$ 
    ```

4.  Check the lab's structure (before running the command shown below,
    ensure that you are in the correct directory:
    `~/pyats-intro-lab`).
    ```shell
    (pyats) cisco@jumpbox:~/pyats-intro-lab$ ls -l
    ```
Check the list of files and refer to the description of each file depicted in the table below (see Table 1).

### Files used in the lab

**NOTE:** The following files are in the **labpyats** directory and will
be used throughout the lab.
```
  ------------------------------------------------------------------------
  Filename                   Description                        Task #
  -------------------------- ---------------------------------- ----------
  pyats_testbed.yaml         Testbed file for pyATS (in YAML)   

  task10_runtestsjob.py      pyATS job file to run tests from   Scenario
                             Task 10                            10

  Task4_labpyats.py          The task for collection of show    Scenario 4
                             commands                           

  Task5_labpyats.py          The initial task for pyATS         Scenario 5
                             exploration                        

  task61_labpyats.py         Test to verify log messages        Scenario 6
                             (asav-1 only)                      

  task62_labpyats.py         Test to verify log messages (all   Scenario 6
                             devices)                           

  task7_labpyats.py          Test to verify service contracts   Scenario 7
                             coverage                           

  task8_labpyats.py          Test to verify routing information Scenario 8

  task9_labpyats.py          Test to verify reachability        Scenario 9
                             between devices (ping)             
  ------------------------------------------------------------------------
```
Table 1: Files used in the lab

**This concludes Scenario 1.**

## Scenario 2.  Explore pyATS Testbed File

Value Proposition: In this task we will explore pyATS testbed file used
in the lab.

For pyATS to be able to work with network topology, it must know the
following basic information: management interfaces, IP addresses,
connection protocol and connections between network devices.

This information is stored in pyATS testbed file (in YAML format).

### Steps

The Testbed YAML file for pyATS has been pre-created for this lab and is
named **pyats_testbed.yaml**.

1.  Change to the directory that contains the lab files:
    ```shell
    cd ~/pyats-intro-lab/
    ```
2.  Open the pre-created `pyats_testbed.yaml` file in the Nano editor
    by entering the `nano pyats_testbed.yaml` command.
    ```
    nano pyats_testbed.yaml
    ```
3.  The output of the command should contain the following:

```yaml
testbed:
  name: pyATS Lab
  credentials:
    default:
      username: "%ENV{PYATS_USERNAME}"
      password: "%ENV{PYATS_PASSWORD}"
    enable:
      password: "%ENV{PYATS_AUTH_PASS}"
    line:
      password: "%ENV{PYATS_AUTH_PASS}"

devices:
  cat8000v-1:
    os: iosxe
    platform: csr1000v
    type: router
    connections:
      console:
        protocol: ssh
        ip: 192.168.1.202
        port: 22

...

topology:
  cat8000v-1:
    interfaces:
      GigabitEthernet2:
        ipv4: 10.0.0.5/30
        link: cat8000v-1-to-nx-osv-1
        type: ethernet
      GigabitEthernet3:
        ipv4: 10.0.0.9/30
        link: cat8000v-1-to-nx-osv-1#1
        type: ethernet
      GigabitEthernet1:
        ipv4: 192.168.1.202/24
        link: flat
        type: ethernet

```


**NOTE:** Note that username and passwords to access devices are not
stored in the YAML file:

```yaml
  credentials:
    default:
      username: "%ENV{PYATS_USERNAME}"
      password: "%ENV{PYATS_PASSWORD}"
    enable:
      password: "%ENV{PYATS_AUTH_PASS}"
    line:
      password: "%ENV{PYATS_AUTH_PASS}"
```
We recommend that you store credentials separately and at least as
environmental variables.

4.  Exit Nano without saving, pressing:
    ```
    Ctrl + x
    ```

5.  Create enviroment variables file `.env` for PYATS with credentials to
    access all devices are preconfigured. 
    ```shell
    cat <<EOF > .env
    PYATS_USERNAME=cisco
    PYATS_PASSWORD=cisco
    PYATS_AUTH_PASS=cisco
    PYATS_USERNAME_NX=admin
    PYATS_PASSWORD_NX=admin
    PYATS_AUTH_PASS_NX=admin
    EOF
    export $(cat .env | xargs)
    ```
    
    The output of the command should contain the following. Check these environment variables from a Bash shell:
    ```shell
    echo $PYATS_USERNAME $PYATS_PASSWORD $PYATS_AUTH_PASS
    cisco cisco cisco

    echo $PYATS_USERNAME_NX $PYATS_PASSWORD_NX $PYATS_AUTH_PASS_NX
    admin admin admin
    ```

Now we have all the required information to start our tests with pyATS.

**This concludes Scenario 2.**

## Scenario 3.  Observe pyATS Capabilities using the pyATS Shell

Value Proposition: We believe it's always faster to start learning about
pyATS in an interactive format where you can try different pyATS
functions. It allows you to run commands and see results immediately,
instead of making small changes in Python code and re-running it after
every minor change.

pyATS has an interactive shell for developing tests. It's run from Bash
shell in the following way:

pyats shell \--testbed-file \<testbed_file_name\>

We will call the pyATS interactive shell "pyATS shell" throughout this
guide.

Let's begin with the pyATS shell, using it with pyats_testbed.yaml,
which we've seen in the previous scenario.

The following pyATS methods would be used in this scenario:

- pyATS connect

- pyATS execute

- pyATS parse

- pyATS learn

- pyATS diff

### Steps

1.  Enter the following command to run the pyATS shell command from the
    Bash shell and specify the YAML testbed file as the parameter. After
    about 10 seconds, the interactive shell opens. This is where you can
    input the Python code.
    ```shell
    pyats shell --testbed-file pyats_testbed.yaml
    ```

2.  The output of the command should contain the following (version of
    Python might be different):
    ```shell
    Welcome to pyATS Interactive Shell
    ==================================
    Python 3.12.3 (main, Jun 19 2026, 12:46:00) [GCC 13.3.0]

    >>> from pyats.topology.loader import load
    >>> testbed = load('pyats_testbed.yaml')
    -------------------------------------------------------------------------------            
    >>> 
    ```

3.  Check the devices included in the lab's testbed.

    ```shell
    >>> testbed.devices
    ```
4.  The output of the command should contain the following:

    ```shell
    TopologyDict({'cat8000v-1': <Device cat8000v-1 at 0x7066d775c380>, 'csr1000v-1': <Device csr1000v-1 at 0x7066d5be49b0>, 'nx-osv-1': <Device nx-osv-1 at 0x7066d57a7bc0>})
    ```
5.  Create variables (Python objects) to call devices easily:

    ```
    >>> nx = testbed.devices['nx-osv-1']
    >>> cat = testbed.devices['cat8000v-1']
    ```

6.  Connect and collect raw output from devices.

    6.1 Connect to devices from the pyATS shell:
    ```
    >>> nx.connect()
    >>> cat.connect()
    ```

    6.2  Let's prepare ourselves for our first test and collect `show inventory` command output from the devices.
    ```
    >>> nx.execute('show inventory')
    >>> cat.execute('show inventory')
    ```

7.  Verify the collected information in the output of each command. Pay
    attention to the output of both execute methods returned as plain
    text (string type in Python):
    ```shell
    >>> nx.execute('show inventory')

    2026-07-29 21:07:37,874: %UNICON-INFO: +++ nx-osv-1 with via 'console': executing command 'show inventory' +++
    show inventory
    NAME: "Chassis",  DESCR: "Nexus9000 C9300v Chassis"              
    PID: N9K-C9300v          ,  VID:     ,  SN: 9PG64ESO0IB          

    NAME: "Slot 1",  DESCR: "Nexus 9000v 64 port Ethernet Module"   
    PID: N9K-X9364v          ,  VID:     ,  SN: 9V69STE72U5          

    NAME: "Slot 27",  DESCR: "Nexus 9000v 64 port Ethernet Module"   
    PID: N9K-vSUP            ,  VID:     ,  SN: 9DO0816GAPA          

    nx-osv-1# 
    'NAME: "Chassis",  DESCR: "Nexus9000 C9300v Chassis"              \r\nPID: N9K-C9300v          ,  VID:     ,  SN: 9PG64ESO0IB          \r\n\r\nNAME: "Slot 1",  DESCR: "Nexus 9000v 64 port Ethernet Module"   \r\nPID: N9K-X9364v          ,  VID:     ,  SN: 9V69STE72U5          \r\n\r\nNAME: "Slot 27",  DESCR: "Nexus 9000v 64 port Ethernet Module"   \r\nPID: N9K-vSUP            ,  VID:     ,  SN: 9DO0816GAPA'
    ```

    ```shell
    >>> cat.execute('show inventory')

    2026-07-29 21:08:52,623: %UNICON-INFO: +++ cat8000v-1 with via 'console': executing command 'show inventory' +++
    show inventory
    NAME: "Chassis", DESCR: "Cisco Catalyst 8000V Edge Chassis"
    PID: C8000V            , VID: V00  , SN: 9R93K6PAVJ4

    NAME: "module R0", DESCR: "Cisco Catalyst 8000V Edge Route Processor"
    PID: C8000V            , VID: V00  , SN: JAB1303001C

    NAME: "module F0", DESCR: "Cisco Catalyst 8000V Edge Embedded Services Processor"
    PID: C8000V            , VID:      , SN:            


    cat8000v-1#
    'NAME: "Chassis", DESCR: "Cisco Catalyst 8000V Edge Chassis"\r\nPID: C8000V            , VID: V00  , SN: 9R93K6PAVJ4\r\n\r\nNAME: "module R0", DESCR: "Cisco Catalyst 8000V Edge Route Processor"\r\nPID: C8000V            , VID: V00  , SN: JAB1303001C\r\n\r\nNAME: "module F0", DESCR: "Cisco Catalyst 8000V Edge Embedded Services Processor"\r\nPID: C8000V            , VID:      , SN:'
    ```

8.  Collect structured data output using `parse` command.

    8.1 Import `pprint` python module to represent collected output in pretty format.
    ```shell
    >>> from pprint import pprint
    ```
    8.2  Run `parse` command to convert device output into a Python dictionary, which stores the device data as a set of key-value pairs.
    ```shell
    >>> out = nx.parse('show inventory')
    ```

    8.3  Verify collected information using **pprint** command.

    ```shell
    >>> pprint(out)

    {'name': {'Chassis': {'description': 'Nexus9000 C9300v Chassis',
                    'pid': 'N9K-C9300v',
                    'serial_number': '9PG64ESO0IB',
                    'slot': 'None'},
        'Slot 1': {'description': 'Nexus 9000v 64 port Ethernet Module',
                    'pid': 'N9K-X9364v',
                    'serial_number': '9V69STE72U5',
                    'slot': '1'},
        'Slot 27': {'description': 'Nexus 9000v 64 port Ethernet Module',
                    'pid': 'N9K-vSUP',
                    'serial_number': '9DO0816GAPA',
                    'slot': '27'}}}
    ```

    8.4  Since information is collected in Python dictionary, we can call any value, using its key. Collect serial number of chassis using its key.
    ```shell
    >>> print(out['name']['Chassis']['serial_number'])
    9PG64ESO0IB
    ```

9.  Collect features state using `learn` command.

    9.1  Run `learn` command to get the state of the feature (`ospf` in our case) into a Python dictionary, which stores the device data as a set of key-value pairs.
    ```shell
    >>> ospf_state_before = nx.learn('ospf')
    ```

    9.2  Print collected output to observe structure of Python dictionary.
    ```shell
    pprint(ospf_state_before.info)
    ```

    9.3  Run parse command to collect interfaces output when network.
    ```shell
    int_before = nx.parse('show interface')
    ```
    9.4  Now impose failure in the topology, shutting down the interface
    `Ethernet1/1` on device `nx-osv-1`.

    9.4.1  Open another SSH session to jumpbox
    ```shell
    ssh cisco@10.10.10.27
    ```

    9.4.2  Connect to `nx-osv-1` using password `cisco`
    ```shell
    ssh cisco@192.168.1.203

    ```

    9.4.3.  Disable interface `Ethernet1/1` on `nx-osv-1`.
    ```shell
    configure terminal
    interface Ethernet1/1
    shutdown
    ```
    9.4.4  In pyATS shell run `learn` command to get the state of the feature (`ospf` in our case) into a Python dictionary, which stores the device data as a set of key-value pairs.
    ```shell
    >>> ospf_state_after = nx.learn('ospf')
    ```
    9.4.5 Import PyATS Diff package and compare previous (working) and current
        state (failed) to understand what have changed and further
        troubleshoot the problem.
    ```shell
    >>> from genie.utils.diff import Diff
    >>> diff = Diff(ospf_state_before.info, ospf_state_after.info)
    >>> diff.findDiff()
    >>> print(diff)
    ```
    9.4.6  PyATS Diff can compare outputs of structured data collected by parse command.

    9.4.7  Parse "show interface" to collect interfaces output into a Python dictionary.
    ```shell
    >>> int_after = nx.parse('show interface')
    ```
    9.4.8 Compare before and after outputs, using PyATS Diff package.
    ```shell
    >>> diff2 = Diff(int_before, int_after)
    >>> diff2.findDiff()
    >>> print(diff2)
    ```
    9.4.9 Enable interface `Ethernet1/1` on `nx-osv-1`.
    ```shell
    configure terminal
    interface Ethernet1/1
    no shutdown
    ```
10. Exit the pyATS shell by using the `exit()` command.
    ```shell
    >>> exit()
    (pyats) cisco@jumpbox:~/pyats-intro-lab$ 
    ```

11. PyATS `parse/learn` and `diff` commands can be run right from Linux Shell, and you can start using PyATS without coding skills.

    11.1.  Observe PyATS capabilities from Linux Shell

    11.2.  Run pyATS parse command from Linux Shell
    ```shell
    pyats parse "show interface" --devices nx-osv-1 --testbed-file pyats_testbed.yaml --output parse-work
    ```
    11.3.  Run pyATS learn command from Linux Shell for feature OSPF:
    ```shell
    pyats learn ospf --devices nx-osv-1 --testbed-file pyats_testbed.yaml --output working
    ```
    11.4.  Disable interface `Ethernet1/1` on `nx-osv-1`
    ```shell
    configure terminal
    interface Ethernet1/1
    shutdown
    ```
    11.5.  Return to Linux Shell and collect outputs after failure

    11.6.  Run pyATS parse command from Linux Shell
    ```shell
    pyats parse "show interface" --devices nx-osv-1 --testbed-file pyats_testbed.yaml --output parse-failed
    ```
    11.7.  Run pyATS learn command from Linux Shell for feature OSPF:
    ```shell
    pyats learn ospf --devices nx-osv-1 --testbed-file pyats_testbed.yaml --output failed
    ```
    11.8.  Run pyATS diff for parsed commands from Linux Shell:
    ```shell
    pyats diff parse-work parse-failed
    cat ./diff_nx-osv-1_show-interface_parsed.txt
    ```
    11.9.  Run pyATS diff for learned states from Linux Shell:
    ```shell
    pyats diff working failed
    cat ./diff_ospf_nxos_nx-osv-1_ops.txt
    ```
    11.10. Don't forget to enable interface
    ```shell
    configure terminal
    interface Ethernet1/1
    no shutdown
    ```
**This concludes Scenario 3.**

## Scenario 4.  Collect Show Commands from the Network Devices

![**That's' fine that I have known so far, but how I can use this
knowledge in my day-to-day
work?**](./Lab_Guide-images/media/image14.png)

**That's' fine that I have known so far, but how I can use this
knowledge in my day-to-day work?**

Josh is curious about more practical use-cases for pyATS so let's start
with them.

Value Proposition: In this task, we will use the knowledge we have
gained from the previous task to write a script that collects 'show
inventory' command from each device in the testbed. The output of this
command will be saved in the file, created by the script
**collected_task4.** These outputs can be used later if you want to
compare the future state of the network with the current one. Since it's
required to collect outputs from all the devices in the testbed, in this
task we will work with the **testbed.devices** object, and iterate over
all the devices contained in this object to collect an output of the
required commands from each device.

### Steps

1.  Let's connect to pyATS and check parts of the code before running
    the final script. In the beginning, we will check the structure of
    **testbed.devices** object.

$ pyats shell --testbed-file pyats_testbed.yaml

In [1]: **print(testbed.devices)**

1.  Check the output.

Out[1]: [TopologyDict]({['asav-1']: <[Device
asav-1] at 0x7f60bef1da90\>, [\'csr1000v-1\']: \<[Device
csr1000v-1] at 0x7f60beee73d0\>, [\'nx-osv-1\']: \<[Device
nx-osv-1] at 0x7f60bda8d850\>})

**NOTE:** As you can see from the output in the previous step,
**\'Device \<device_name\>\'** objects are contained as dictionary
values in the object of **TopologyDict** class. The device names are
used as dictionary keys.

1.  In this task we will apply standard dictionary method: **items()**
    to get **keys** (device names) and **values** (respective device
    objects). For iteration, the **for** loop will be used:

+-------------------------------------------+--------------------------+
| for **[device_name]**,             | **device_name** - stores |
| **[device]** in                    | hostname of a device     |
| testbed.devices.items():                  |                          |
|                                           | **device** - stores      |
| device.connect()                          | device object            |
+===========================================+==========================+
| try:                                      | **device.execute()**     |
|                                           | method - will be used to |
| [**device.execute**(\'show                | get the output of        |
| inventory\')]                      | **\'show inventory\'**   |
|                                           | command                  |
| print(\'#########################\\n\')   |                          |
+-------------------------------------------+--------------------------+

: Table 2: Code Description

**NOTE:** Python uses **Indentation** (the spaces at the beginning of a
code line) to specify code blocks.

![Figure 9: Python Indentation
Example](./Lab_Guide-images/media/image15.png)

**NOTE:** To preserve indentation during copy and paste, we will use
approach with **%cpaste** below.

1.  Paste the following snippet to pyATS console:

    1.  Place the following iPython command in the beginning of code:

**%cpaste**

2.  Copy and paste the code into the pyATS console:

from unicon.core.errors import EOF, SubCommandFailure

for device_name, device in testbed.devices.items():

print(\'#########################\')

print(f\'#####device_name = {device_name}, device = {device}\')

print(f\'#####device_name = {device_name}, device_object_type =
{type(device)}\')

[device.connect(log_stdout=False)]

[print(\'#####Output:\')]

try:

[out = device.execute(\'show inventory\')]

[print(f\'{out}\')]

except SubCommandFailure as e:

if isinstance(e.\_\_cause\_\_, EOF):

print(\'Connection closed, try reconnect\')

device.disconnect()

device.connect()

3.  End the code with **\--**

![Figure 10: Code Insertion
Result](./Lab_Guide-images/media/image16.png)

1.  Check the result of this code. Now each device should return the
    output of **\'show inventory\'** command.

**NOTE:** If a device connection is closed or terminated unexpectedly
after it has already connected to a device, there will be multiple
errors generated (for example, the Python **EOF** exception would be
invoked) at the time of command execution.

To handle this situation, it's required to add the following code to
reconnect to a device in case a broken connection to a device has been
detected:

from unicon.core.errors import EOF, SubCommandFailure

try:

device.execute(\'show inventory\')

except SubCommandFailure as e:

if isinstance(e.\_\_cause\_\_, EOF):

print(\'Connection closed, try reconnect\')

device.disconnect()

device.connect()

Also refer to the "EOF Exception handling" chapter in the following
document for more details:

<https://pubhub.devnetcloud.com/media/unicon/docs/user_guide/services/generic_services.html>

1.  Exit the pyATS shell by using the **exit** command. Now we are ready
    to go through the final version of the script gathering commands
    specified from all the devices in the testbed and saving them to
    file on Linux (proceed to the step [7](#_Ref68563599)).

2.  []{#_Ref68563599 .anchor}Open the prepared script
    **task4_labpyats.py** in Nano editor.

**\$ nano task4_labpyats.py**

1.  Before diving into the details of the code, study the explanation of
    the code given below.

The script **task4_labpyats.py** has the following Python functions:

+--------------------------------------+-------------------------------+
| **def main()**                       | The main function (see "1" on |
|                                      | the illustration that         |
|                                      | follows). It calls the        |
|                                      | **collect_device_commands**   |
|                                      | function (see "2").           |
+======================================+===============================+
| **def collect_device_commands(       | The function that does most   |
| command_to_gather,                   | of the job. The main tasks    |
| output_filename)**                   | this function performs        |
|                                      | include the following:        |
|                                      |                               |
|                                      | 1.  Iterates over devices -   |
|                                      |     see "3" (in the way it    |
|                                      |     has been done in the      |
|                                      |     previous steps). For each |
|                                      |     device:                   |
|                                      |                               |
|                                      | 2.  Connects to the device    |
|                                      |     (see "4").                |
|                                      |                               |
|                                      | 3.  Writes output of the      |
|                                      |     commands for this device  |
|                                      |     to a file -- see "5".     |
+--------------------------------------+-------------------------------+
| **def                                | This is a supplementary       |
| write_commands_to_file(abs_filename, | function and it's used to     |
| command_output)**                    | write the output of commands  |
|                                      | to a file (see "5").          |
+--------------------------------------+-------------------------------+

: Table 3: task4_labpyats.py Main Functions

**NOTE:** To simplify the script, the name of the testbed is hard-coded
into the **main():**

**testbed_filename = \'/home/cisco/labpyats/pyats_testbed.yaml\'**

In further scripts, the name of a testbed file will be input as a
parameter of the script.

![Figure 11: TASK4_LABPYATS.PY Code
Structure](./Lab_Guide-images/media/image17.emf)

**NOTE:**

**log_stdout=False** option in **device.connect** call:

**device.connect(log_stdout=False)**

It will disable all logging to a screen for the whole connection session
to this device (until disconnection takes place or until log_stdout is
set to **True**).

For the script collecting many commands, it would be preferred to prune
the output of the commands to the console using this method.

1.  Exit Nano without saving, pressing:

**Ctrl + x**

1.  Now run the script:

**\$ python task4_labpyats.py**

1.  Check that there is a new file created: **collected_task4**. Check
    the time when it was created.

**\$ ls -l \~/labpyats \| grep collected_task4**

Sample output in Bash shell:

-rw-rw-rw- 1 cisco cisco 1126 [Mar 21 13:02] collected_task5

1.  Check content of collected_task4 file.

**\$ cat collected_task4**

**This concludes Scenario 4.**

5.  Write the Test Script using pyATS Library

Value Proposition: Now let's write our first test script on Python using
the pyATS library. Our test script will connect to all the devices in
the testbed and print the results of the connection. If the connections
to all the devices are successful, then the test will pass, else it will
fail. Using this simple test script, we will learn the structure of the
pyATS test script file.

The pyATS test script is a file with the Python code which uses the
pyATS library.

The structure of the pyATS test script is modular and straightforward.

Each test script is written in a Python file and split into three major
sections (Python classes) -- see the illustration below for a graphical
representation:

- **Common Setup:** The first section in the test script, run at the
  beginning. It performs all the \"common\" setups required for the
  script.

- **Testcase(s):** A self-contained individual unit of testing. Each
  testcase is independent of the other testcases.

- **Common Cleanup:** The last section in the test script, performs all
  the \"common\" cleanups at the end of execution.

Each of these sections is further broken down into smaller subsections
(Python methods of the class).

**NOTE:** Both Common Setup and Common Cleanup could be only one in a
script, whereas there might be multiple test cases in one test script.

![Figure 12: structure of the pyATS test
script](./Lab_Guide-images/media/image18.emf)

### Steps

1.  Let\'s verify our first test script. Open the file
    **task5_labpyats.py** and observe its structure:

**\$ nano task5_labpyats.py**

2.  Pay special attention to the following part of the code. Whereas
    it\'s not related to only this task, it will help you understand the
    logging capabilities of pyATS that would be used in other tasks in
    this lab:

\# Import of pyATS logging banner

from pyats.log.utils import banner

\<..\>

\# This section sets up logging (ensure the log.level is the same or
higher than

\# level of log.info where banner is used)

global log

[log = logging.getLogger(\_\_name\_\_)]

[log.setLevel(logging.INFO)]

\<..\>

\# Use pyATS logging banner to format the output

[log.info](banner(f\"Connect to device \'{device.name}\'\"))

3.  When the pyATS logging banner is used, the following format of
    message would be shown in the output of the test.

![Figure 13: Output of pyATS Logging
Banner](./Lab_Guide-images/media/image19.png)

**NOTE:** The pyATS logging banner itself does not perform logging, and
instead only performs style formatting of its input messages. Hence, the
**log.info(banner(\"logging message\")**) construction is used in the
code for logging.

Since the banner is logged with INFO logging level, it's required to set
logging level up to INFO (default is WARNING):

**log.setLevel(logging.INFO)**

4.  Let's look at the main contents of this example.

Python class **common_setup** which is inherited from
**aetest.CommonSetup** represents the major section "Common Setup" (see
the following illustration). The Python class **common_setup** is where
initializations and preparations before the actual script's testcases
should be performed. For this reason, code in class **common_setup** is
always run first, before all the testcases.

Refer to the description of the code of this Python class shown below:

class common_setup(aetest.CommonSetup):

\@aetest.subsection

def establish_connections(self, pyats_testbed):

[\# Pass testbed file into class method]

device_list = \[\]

[\# Load all devices from testbed file and try to connect to
them]

for device in pyats_testbed.devices.values():

log.info(banner(f\"Connect to device \'{device.name}\'\"))

try:

[device.connect(log_stdout=False)]

except errors.ConnectionError:

self.failed(f\"Failed to establish \"

f\"connection to \'{device.name}\'\")

device_list.append(device)

[\# Pass list of devices to testcases]

self.parent.parameters.update(dev=device_list)

The following code is used to load testbed file from filename specified
as command-line option (**\--testbed** is a command line key, **dest**
-- specifies name of object that would represent testbed file in code):

if \_\_name\_\_ == \'\_\_main\_\_\':

parser = argparse.ArgumentParser()

[\# Load testbed file which is passed as command-line argument]

[parser.add_argument(\'\--testbed\', dest=\'pyats_testbed\',]

[type=loader.load)]

args, unknown = parser.parse_known_args()

aetest.main(\*\*vars(args))

5.  Exit Nano without saving, pressing:

**Ctrl + x**

6.  Let\'s run our first test script. This test script will try to
    connect to all the devices in the testbed and print the results of
    these attempts:

\$ **python task5_labpyats.py \--testbed pyats_testbed.yaml**

7.  Upon finishing the test script, pyATS generates a report of
    Success/Failed testcases, the **common_setup** section is also
    treated as the testcase with subsection **establish_connections**.
    Since all the devices are reachable, the testcases should finish
    successfully (PASSED). Refer to the following illustration.

![Figure 14: Scenario 5
output](./Lab_Guide-images/media/image20.png)

**This concludes Scenario 5.**

6.  Verify Log Messages

Value Proposition: In this test case, we will verify that the logging
messages with ERROR or WARN are not present on the devices in the
testbed.

The high-level logic of the test case will be as follows:

- Connect to each device in the testbed.

- Collect the output of **show logging \| i ERROR\|WARN**.

- If the output contains more than 0 strings, then ERROR messages were
  found and the test should fail for this device. Otherwise, the test
  should succeed.

### Steps

1.  Before creating our testcase, connect to ASA. Launch **PuTTY** and
    connect to **asav-1**.

User Access Verification

Password: [cisco]

asav-1\> **enable**

Password: [cisco]

asav-1#

asav-1# clear logging buffer

asav-1#

2.  Let\'s open the pyATS shell and check it out.

**\$** pyats shell \--testbed-file pyats_testbed.yaml

3.  Input the following code into pyATS shell:

In \[1\]: **csr = testbed.devices\[\'csr1000v-1\'\]**

**asa = testbed.devices\[\'asav-1\'\]**

**csr.connect()**

**asa.connect()**

4.  Let\'s verify whether there are any errors or warning messages in
    the logs:

In \[1\]: **out1 = csr.execute(\'show logging \| i ERROR\|WARN\')**

**out2 = asa.execute(\'show logging \| i ERROR\|WARN\')**

**NOTE:** The output for ASA should be empty.

If you don't see any ERROR logs on the **csr1000v-1** device, then:

1.  Connect to CSR:

Launch PuTTY and connect to **csr1000v-1**. Username:
**[cisco]**, password: **[cisco]**

2.  Generate a test ERROR message:

csr1000v-1# **send log \'Test ERROR message for pyATS\'**

3.  Repeat step 3 above for CSR in the pyATS shell:

**out1 = csr.execute(\'show logging \| i ERROR\|WARN\')**

5.  To check whether there is an empty or non-empty output, we will use
    the Python **len()** built-in function, which returns the length of
    the given string. If the collected output is empty, then **len()**
    of the output will be 0, otherwise, the result will be greater than
    0.

Input into pyATS shell:

In \[1\]: **len**(out2)

The resulting length is 0, means output from ASA is empty:

Out \[1\]: **0**

Input into pyATS shell:

In \[1\]: len(out1)

The resulting length is greater than 0, which means the output from CSR
is not empty:

Out \[1\]: **664**

6.  Exit pyATS shell using the **exit** command.

7.  Open the file **task61_labpyats.py** in Nano editor:

\$ **nano task61_labpyats.py**

This file reuses the **establish_connections(self, testbed)** method
from **task5_labpyats.py** (used in previous scenarios), which make
connections to all devices in the testbed.

![](./Lab_Guide-images/media/image21.png)NOTE: Pay special attention to the method
self.parent.parameters.update(dev=device_list), located at the end of
the establish_connections(self,testbed) method.

Where **self.parent.parameters** is an attribute of class **aetest**,
and **aetest** is the class from which all the testcase classes and
**MyCommonSetup** class are inherited from:

class MyCommonSetup(aetest.CommonSetup):

\<...\>

class VerifyLogging(aetest.Testcase):

\<...\>

Using **self.parent.parameters** attribute arguments can be passed
between different classes.

As an example, in the class **MyCommonSetup**, we store all the devices
from the variable **device_list** in the parameter
**parameters\[\'dev\'\]**.

self.parent.parameters.update(dev=device_list)

Then we can access all the devices in class VerifyLogging, using the
method **self.parent.parameters\[\'dev\'\]**.

8.  Pay special attention to the code in class **VerifyLogging**, which
    is used to implement the approach that has been tested using the
    pyATS shell: if length of output is greater than zero, it means that
    output contains ERROR or WARN message. Testcase should be marked as
    Failed in this case.

NOTE: **device.connect(log_stdout=False)** is used in this example (see
**def establish_connections**).

This code **(log_stdout=False) -** disables all logging to a screen for
the whole connection session. To make the execution of the command on a
device visible (**show logging \| i ERROR\|WARN**) in the output of the
test, the following code is used:

**any_device.log_user(enable=True)**

[\
]

[class VerifyLogging(aetest.Testcase):]

\<..\>

\@aetest.test

def error_logs(self):

any_device = self.parent.parameters\[\'dev\'\]\[0\]

any_device.log_user(enable=True)

output = any_device.execute(\'show logging \| i ERROR\|WARN\')

if len(output) \> 0:

self.failed(\'Found ERROR in log, review logs first\')

else:

pass

9.  Note that the Setup section of the test case is not used, therefore
    **[pass]** is written in this function. We will use the Setup
    section of the test case later when we execute the **show logging \|
    i ERROR\|WARN** command on multiple devices.

\@aetest.setup

def setup(self):

[pass]

10. Exit Nano without saving, pressing:

**Ctrl + x**

11. Execute the test script **task61_labpyats.py** and check the results
    section.

\$ **python task61_labpyats.py \--testbed pyats_testbed.yaml**

The Testcase **error_log** will run only for one device. Scroll above
the results section and you will see to which device is related to this
output.

![](./Lab_Guide-images/media/image22.png)

We have learned how to run a testcase for only one device, now we need
to get familiar with the **aetest.loop** method, which will let us
repeat an elementary test case (written for one device) for every device
in the testbed.

12. Open the file **task62_labpyats.py** once again.

\$ **nano task62_labpyats.py**

In this task we will learn dynamic loops, which will create loops based
on information that is only available during a script run.

This approach is helpful if we don't want to hardcode device names
inside our testcase, but want to dynamically load devices from testbed
file and run testcases across them.

13. Pay special attention to the code in **error_logs** method. It
    receives **[device]** object as an argument on input and
    collects the command from this **device**.

![](./Lab_Guide-images/media/image23.png)

14. Next, check the **setup(self)** method of class **VerifyLogging**.
    Method **setup(self)** is used to load all the devices from the
    testbed and to run the **error_logs** method for each device.

![](./Lab_Guide-images/media/image24.png)

**NOTE:** **[aetest.loop.mark()]** instructs method
**self.error_logs** to take an argument for input variable
**\'device\'**, one-by-one from the devices list and run a testcase for
each device separately.

15. Exit Nano without saving, pressing:

**Ctrl + x**

16. Execute the test script; testcase **error_logs** will run for all
    the devices in the testbed:

\$ **python task62_labpyats.py \--testbed pyats_testbed.yaml**

17. Check the **VerifyLogging** results section. The test for **asav-1**
    should pass, whereas for **csr1000v-1** and **nx-osv-1** should
    fail, because these devices have error messages in the logs.

![Figure 15: Scenario 6
Output](./Lab_Guide-images/media/image25.png)

**This concludes Scenario 6.**

7.  Verify the Service Contracts Coverage

Value Proposition: In this test case, we have the list of devices'
serial numbers, covered by the service contracts, and we must verify
that all the devices in the testbed are covered by the service
contracts. This ensures you will be able to open a TAC case if something
goes wrong when the network is in production.

High-level logic of the test will be as follows:

- Connect to each device in the testbed.

- Parse the output of **show inventory** to find the device's serial
  number (SN).

- Verify whether SN is in the list, covered by the service contracts.

### Steps

1.  Let\'s use the pyATS shell to check our idea.

**\$ pyats shell \--testbed-file pyats_testbed.yaml**

2.  Input the following code into pyATS shell:

In \[1\]: **csr = testbed.devices\[\'csr1000v-1\'\]**

**asa = testbed.devices\[\'asav-1\'\]**

**nx = testbed.devices\[\'nx-osv-1\'\]**

**csr.connect()**

**asa.connect()**

**nx.connect()**

3.  pyATS uses the **parse** method to collect the output of different
    show commands and parses it into a structured format (Python
    dictionary). Let\'s collect the output of \'show inventory\'
    commands and parse it, using the **parse** method.

In \[1\]: out1 = csr.parse(\'show inventory\')

out2 = asa.parse(\'show inventory\')

out3 = nx.parse(\'show inventory\')

4.  Now we can observe the structure of parsed outputs. We are starting
    with the parsed output for **csr1000v-1**. Review it and pay special
    attention to the highlighted sections.

**NOTE:** The Python library **pprint** will be imported in this task.
This is used to break the output (Python dictionary) onto multiple
lines, which is easier to check, instead of having it all on one line.

In \[1\]: **import pprint**

**pprint.pprint(out1)**

5.  Observe the output:

Out \[1\]: {[\'main\']: {[\'chassis\']:
{[\'CSR1000V\']: {\'descr\': \'Cisco CSR1000V Chassis\',

\'name\': \'Chassis\',

\'pid\': \'CSR1000V\',

[\'sn\']: \'9KZZ4X737UP\',

\'vid\': \'V00\'}}},

6.  Get the serial number of **csr1000v-1**:

In \[1\]: **out1\[\'main\'\]\[\'chassis\'\]\[\'CSR1000V\'\]\[\'sn\'\]**

7.  The result of the code should contain a serial number collected in
    the previous step[^2]:

Out \[1\]: \'9KZZ4X737UP\'

8.  Obtain the parsed output for **asav-1**.

In \[1\]: pprint.pprint(out2)

9.  Observe the output:

Out \[1\]: {\'[Chassis]\': {\'description\': \'ASAv Adaptive
Security Virtual Appliance\',

\'pid\': \'ASAv\',

\'[sn]\': \'9ABUANH9G5F\',

\'vid\': \'V01\'}}

10. Get the serial number of **asav-1**:

In \[1\]: out2\[\'Chassis\'\]\[\'sn\'\]

11. The result of the code should contain a serial number collected in
    the previous step^2^:

Out \[1\]: **\'**9ABUANH9G5F**\'**

12. Obtain the parsed output for **nx-osv-1**.

In \[1\]: pprint.pprint(out3)

13. Observe the output:

Out \[1\]: {\'[name]\': {\'[Chassis]\': {\'description\':
\'Nexus9000 9000v Chassis\',

\'pid\': \'N9K-9000v\',

\'[serial_number]\': \'9712TV4C2JF\',

\'slot\': \'None\',

\'vid\': \'V02\'},

14. Get the serial number of **nx-osv-1**:

In \[1\]: out3\[\'name\'\]\[\'Chassis\'\]\[\'serial_number\'\]

15. The result of the code should contain a serial number collected in
    the previous step^2^:

Out \[1\]: \'9712TV4C2JF\'

Now we have all the needed information to write the next test script.

16. Exit the pyATS shell using the **exit** command.

17. Open the file **task7_labpyats.py** in Nano editor:

\$ **nano task7_labpyats.py**

18. Review the content of the **Inventory** test case, note that we use
    the data structure learned from pyATS shell in the previous step, to
    extract a serial number from the output of **show** **inventory**:

\@aetest.test

def inventory(self,device):

if device.os == \'iosxe\':

out1 = device.parse(\'show inventory\')

chassis_sn =
[out1\[\'main\'\]\[\'chassis\'\]\[\'CSR1000V\'\]\[\'sn\'\]]

**NOTE:** The path to fetch the serial number from the structures has
been explored in the previous step with pyATS shell. Variables out2 and
out3 are used:

elif device.os == \'nxos\':

out2 = device.parse(\'show inventory\')

chassis_sn =
[out2\[\'name\'\]\[\'Chassis\'\]\[\'serial_number\'\]]

elif device.os == \'asa\':

out3 = device.parse(\'show inventory\')

chassis_sn = [out3\[\'Chassis\'\]\[\'sn\'\]]

19. Exit Nano without saving, pressing:

**Ctrl + x**

20. Execute the test script and check the **Detailed Results** section.

\$ **python task7_labpyats.py \--testbed pyats_testbed.yaml**

What are the results of these testcases? All fails? Do you have a clue
as to why? Continue for the correct answer.

![Figure 16: Failed Tests
Output](./Lab_Guide-images/media/image26.png)

All the tests have failed, since we have serial numbers from a different
network in our contract SNs list at the beginning of
**task7_labpyats.py** file.

contract_sn = \[\'9AQHSSAS8AU\', \'9Q3YV06WJ71\', \'9IFUH4GPSGL\'\]

21. Open the file **task7_labpyats.py** in Nano editor.

\$ **nano task7_labpyats.py**

22. Replace the serial numbers in the list **contract_sn** with SNs from
    our testbed\'s equipment.

23. When you finish, save changes to file **task7_labpyats.py**. By
    pressing:

**Ctrl + O**

File Name to Write: **task7_labpyats.py**

Hit **\[Enter\]**

**NOTE:** Correct SNs from testbed can obtained also from previous
script's output:

2020-01-23T13:20:24: %AETEST-ERROR:Failed reason: 9AQHSSAS8AU is not
covered by contract

\<...\>

2020-01-23T13:20:25: %AETEST-ERROR:Failed reason: 9Q3YV06WJ71 is not
covered by contract

\<...\>

2020-01-23T13:20:26: %AETEST-ERROR:Failed reason: 9IFUH4GPSGL is not
covered by contract

24. Еxecute the changed test script once again:

\$ **python task7_labpyats.py \--testbed pyats_testbed.yaml**

Now all the testcases should succeed:

![Figure 17: Passed Tests
Output](./Lab_Guide-images/media/image27.png)

**This concludes Scenario 7.**

8.  Verify the Routing Information using Parsers and pyATS Learn

Value Proposition: In this test case, we have the list of critical
routes (usually this is a device's loopback interface) and we must check
that these loopbacks are installed in the routing information base (RIB)
of all the devices in the testbed.

High-level logic of the test will be as follows:

- Connect to each device in the testbed.

- Learn routing information from RIB of the devices.

- Verify whether all the critical routes are presented in the device's
  RIB.

### Steps

1.  Let's connect to the pyATS shell and check our idea.

\$ **pyats shell \--testbed-file pyats_testbed.yaml**

2.  Input the following code into pyATS shell:

In \[1\]: **csr = testbed.devices\[\'csr1000v-1\'\]**

**asa = testbed.devices\[\'asav-1\'\]**

**nx = testbed.devices\[\'nx-osv-1\'\]**

**csr.connect()**

**asa.connect()**

**nx.connect()**

pyATS uses the **learn** method to collect the set of show commands
output for a feature configured on the device, to get its snapshot and
store it into a structured format (Python dictionary).

In \[1\]: **csr_routes = csr.learn(\'routing\')**

**nx_routes = nx.learn(\'routing\')**

Now we can observe the structure of the parsed outputs. We are starting
with the parsed output for **csr1000v-1**.

3.  Input the following code into pyATS shell:

In \[1\]: **import pprint**

**pprint.pprint(csr_routes.info)**

4.  Observe the output in pyATS shell:

Out \[1\]:

{[\'vrf\']: {[\'default\']: {[\'address_family\']:
{[\'ipv4\']: {\'routes\':

{[\'10.0.0.12/30\']: {\'active\': True,

\'next_hop\': {\'outgoing_interface\': {\'GigabitEthernet2\':
{\'outgoing_interface\': \'GigabitEthernet2\'}}},

\'route\': \'10.0.0.12/30\',

\'source_protocol\': \'connected\',

\'source_protocol_codes\': \'C\'},

[\'10.0.0.13/32\']: {\'active\': True,

\'next_hop\': {\'outgoing_interface\': {\'GigabitEthernet2\':
{\'outgoing_interface\': \'GigabitEthernet2\'}}},

\'route\': \'10.0.0.13/32\',

\'source_protocol\': \'local\',

\'source_protocol_codes\': \'L\'},

\<...\>

Now we understand that RIB routes for **csr1000v-1** are stored under
the following path:

In \[1\]:
pprint.pprint(csr_routes.info\[\'vrf\'\]\[\'default\'\]\[\'address_family\'\]\[\'ipv4\'\]\[\'routes\'\])

For **nx-osv-1**, RIB routes are stored under the same path as for
**csr1000v-1**:

In \[1\]: pprint.pprint
([nx_routes].info\[\'vrf\'\]\[\'default\'\]\[\'address_family\'\]\[\'ipv4\'\]\[\'routes\'\])

5.  Exit the pyATS shell using the **exit** command.

6.  Open the file **task8_labpyats.py** in Nano editor.

\$ **nano task8_labpyats.py**

7.  Review the content of **routes** testcase, note that we use the path
    to routes in RIB from the previous step to get the routing
    information. First we'll get a snapshot of the **routing** feature.

8.  ![](./Lab_Guide-images/media/image28.png)Then we compare the loopback routes
    stored in **golden_routes list**, with the content of **rib**. If
    the loopback route is not found, then we force the test case to
    fail.

> ![](./Lab_Guide-images/media/image29.png)
>
> ![](./Lab_Guide-images/media/image30.png)

Golden routes are /32 networks of loopback interfaces on **csr1000v-1**
and **nx-osv-1**.

Loopback0 on **csr1000v-1**:

csr1000v-1#sh ip int br

Interface IP-Address OK? Method Status Protocol

GigabitEthernet1 192.168.1.201 YES TFTP up up

GigabitEthernet2 10.0.0.13 YES TFTP up up

GigabitEthernet3 10.0.0.17 YES TFTP up up

[Loopback0 192.168.0.3 YES TFTP up up]

**Loopback0 on NX-OS:**

nx-osv-1# sh ip interface brief vrf all

IP Interface Status for VRF \"default\"(1)

Interface IP Address Interface Status

[Lo0 192.168.0.1 protocol-up/link-up/admin-up]

Eth1/1 10.0.0.14 protocol-up/link-up/admin-up

Eth1/2 10.0.0.18 protocol-up/link-up/admin-up

Eth1/3 10.0.0.6 protocol-up/link-up/admin-up

IP Interface Status for VRF \"management\"(2)

Interface IP Address Interface Status

mgmt0 192.168.1.203 protocol-up/link-up/admin-up

IP Interface Status for VRF \"inside\"(3)

Interface IP Address Interface Status

Lo100 192.168.100.1 protocol-up/link-up/admin-up

Eth1/4 10.0.0.10 protocol-up/link-up/admin-up

9.  Complete this test case by replacing the **\<\<replace me\>\>**
    statement with a rib variable. To accomplish this, you must paste
    the path to the rib routes, which was explored in the previous step:

output.info\[\'vrf\'\]\[\'default\'\]\[\'address_family\'\]\[\'ipv4\'\]\[\'routes\'\]

![](./Lab_Guide-images/media/image31.png)Before insertion:

After insertion:

![](./Lab_Guide-images/media/image32.png)

10. When you finish, save changes to file **task8_labpyats.py**. By
    pressing

**Ctrl + O**

File Name to Write: **task8_labpyats.py**

Hit **\[Enter\]**

11. Execute the test script and check the results section:

\$ **python task8_labpyats.py \--testbed pyats_testbed.yaml**

![Figure 18: Passed Tests
Output](./Lab_Guide-images/media/image33.png)

**This concludes Scenario 8.**

9.  Run PING to Verify Reachability

Value Proposition: In this testcase we must test reachability between
devices (**nx-osv-1** and **csr1000v-1**), using the ping command.

High-level logic of the test will be as follows:

- Connect to each device in the testbed.

- Find links between nx-osv-1 and csr1000v-1.

- Collect IP addresses from both ends of these links.

- Run the ping commands from nx-osv-1 for IP addresses, discovered in
  the previous step.

### Steps

1.  Let\'s connect to pyATS shell and check our idea:

\$ **pyats shell \--testbed-file pyats_testbed.yaml**

2.  Input the following code into pyATS shell:

In \[1\]: **csr = testbed.devices\[\'csr1000v-1\'\]**

**nx = testbed.devices\[\'nx-osv-1\'\]**

3.  pyATS has a **find_links(device_name)** method to find all the links
    between two devices in the topology. Let's find the links between
    **csr1000v-1** and **nx-osv-1**.

In \[1\]: **nx.find_links(csr)**

4.  Observe the output:

Out \[1\]: {\<Link object \'csr1000v-1-to-nx-osv-1\' at
0x7f445194b050\>,

\<Link object \'csr1000v-1-to-nx-osv-1#1\' at 0x7f445194b150\>,

\<Link object \'flat\' at 0x7f445194b410\>}

5.  Exit the pyATS shell using the **exit** command.

Before studying the code and running the next script, let's dive into
the details on how information about a topology is stored in a testbed
object (see the illustration that follows for a graphical representation
of the explanation).

Things to know about the structure of the testbed object (created from
the testbed YAML file specified: **testbed.yaml**):

- The pyATS **Testbed** object contains the Python dictionary
  **devices**.

- Elements of the **devices** dictionary are the **Device** objects.

- Each object in the **devices** dictionary stores dictionary
  **interfaces** (contains **interface** objects).

- Each **interface** object stores the **link** object.

![Figure 19: Testbed Object
Structure](./Lab_Guide-images/media/image34.png)

- The **Testbed** object is the top container object, containing all the
  testbed devices and all the subsequent information that is generic to
  the testbed.

- **Device** objects represent physical and/or virtual hardware in a
  testbed topology.

- **Interface** objects represent a physical/virtual interface that
  connects to a link of some sort (for example, Ethernet, ATM, Loopback,
  and so on).

- **Link** objects represent the connection (wire) between two or more
  interfaces within a testbed topology.

![Figure 20: Links
Representation](./Lab_Guide-images/media/image35.png)

Let's check the structure depicted above using our topology. We will
find all the links connected between **nx-osv-1** and **csr1000v-1**.

**IMPORTANT**: We can get the value of an attribute for each object. For
example, we can get a link to which an interface object belongs by
calling a **link** attribute. We can also reference interfaces which
belong to this link, by calling the **interfaces** attribute in step 6
(see code below).

\$ **pyats shell \--testbed-file pyats_testbed.yaml**

6.  Paste the following snippet to pyATS console:

    1.  Place the following iPython command in the beginning of code:

**%cpaste**

2.  Copy and paste the code into the pyATS console:

csr = testbed.devices\[\'csr1000v-1\'\]

nx = testbed.devices\[\'nx-osv-1\'\]

links = nx.find_links(csr)

for link in links:

print(f\'#{link}\')

for link_iface in link.[interfaces]:

print(f\'##{link_iface}\')

print(f\'###link_iface.ipv4 = {link_iface.ipv4},
{type(link_iface.ipv4)}\')

print(f\'###link_iface.ipv4.ip = {link_iface.ipv4.ip},
{type(link_iface.ipv4.ip)}\')

3.  End the code with **\--**

Refer to the command output:

- **#Link csr1000v-1-to-nx-osv-1** -- represents interfaces of all
  devices connected to the first link between **csr1000v-1** and
  **nx-osv-1**.

- **#Link flat** -- represents interfaces of all devices (**asav-1**,
  **csr1000v-1**, **nx-osv-1**) connected to a management network.

- **#Link csr1000v-1-to-nx-osv-1**#1 - represents interfaces of all
  devices connected to the second link between **csr1000v-1** and
  **nx-osv-1**.

![Figure 21: Scenario 9 Script
Output](./Lab_Guide-images/media/image36.png)

7.  Open the file **task9_labpyats.py** in Nano editor:

\$ **nano task9_labpyats.py**

8.  Review the content of the **PingTestcase** test case, look at the
    **def setup(self)** function. Code in this function follows the
    logic used in the previous step:

- Get all the links between **nx-osv-1** and **csr1000v-1**
  (nx.find_links(csr).

- Get interfaces for each link (**for iface in links.interfaces**) and
  append its IPv4 address (**iface.ipv4.ip**) into list **dest_ips**, to
  use them further in **ping** commands.

To exclude management IP addressing space, there is a check whether an
IP address on a link is from a management address space (if dest_ip not
in mgmt_net). If an IP address is from a management IP address, it's not
appended to the list dest_ips.

**NOTE:** Note that the IP address in the **link_iface.ipv4.ip** object
is of the IPv4Address type so we can check whether it overlaps with
IPv4Network without any conversion of type (hence **if dest_ip not in**
**mgmt_net** is used).

The code of the **setup(self)** function is shown below:

![](./Lab_Guide-images/media/image37.png)

![](./Lab_Guide-images/media/image38.png)

A **ping** command for each IPv4 address of both ends of the links
between **nx-osv-1** and **csr1000v-1** is executed in the function
**def ping(self, dest_ip)**.

**NOTE:** Note the following:

1\. In this task we are not passing **Device** objects into
**\@aetest.test** from **\@aetest.setup** using **aetest.loop.mark** as
it has been done in previous tasks:

**aetest.loop.mark(self.error_logs, device=devices)**

2\. In this task we are passing **dest_ip** one-by-one from the
**dest_ips** list:

**aetest.loop.mark(self.ping, dest_ip=dest_ips)**

3\. To get a Device object we call the **self.parent.parameters**
attribute:

**nx = self.parent.parameters\[\'testbed\'\].devices\[\'nx-osv-1\'\]**

The string returned by a ping operation is shown below. The field that
must be extracted is marked [yellow]:

5 packets transmitted, 5 packets received, [0.00%] packet loss

To check this field, we use a regular expression, it extracts packet
loss from the ping command's output. If the loss rate is less than 20%
(to accommodate the potential first ping drop due to ARP resolution)
then the test case should pass successfully:

[nx =
self.parent.parameters\[\'testbed\'\].devices\[\'nx-osv-1\'\]]

try:

[result = nx.ping(dest_ip)]

\<...\>

else:

[m = re.search(r\"(?P\<rate\>\\d+)\\.\\d+% packet loss\",
result)]

loss_rate = m.group(\'rate\')

[if int(loss_rate) \< 20:]

[self.passed(f\'Ping loss rate {loss_rate}%\')]

else:

self.failed(\'Ping loss rate {loss_rate}%\')

9.  Exit Nano without saving, pressing:

**Ctrl + x**

10. Execute the created test script and check the **results** section;
    all pings should succeed:

\$ **python task9_labpyats.py \--testbed pyats_testbed.yaml**

![Figure 22: Passed Tests
Output](./Lab_Guide-images/media/image39.png)

**This concludes Scenario 9.**

10. []{#_Toc48032952 .anchor}Show the Results of Tests in a Browser

Value Proposition: In this last task, we will see how to show the
results of the tests in a more user-friendly way in a browser. For this,
the pyats run job command will be used in a Bash shell.

When a test is run using **pyats run job** it adds the following
advantages:

- Logs of test runs are saved into the archive

- Graphical representation of test results in a browser

- Ability to run tests in different Python scripts

To use **pyats run job**, a special file "job file" (written in Python)
should be created.

**A job file looks as shown below:**

**[\<test_name1\>]** - specifies the path in the system to the
Python file with the first list of tests (for example
**task8_labpyats.py**).

**[\<test_name2\>]** - specifies the path to the Python file with
the second list of tests (for example **task9_labpyats.py**).

The method **run** from the imported library **ats.easypy** instructs
the system to run tests in sequence.

import os

from ats.easypy import run

def main():

\# Find the location of the script in relation to the job file

[\<test_name1\>] =
os.path.join(\'[\<file_with_tests1.py\>]\')

[\<test_name2\>] =
os.path.join(\'[\<file_with_tests2.py\>]\')

\# Execute the testscript

run(testscript=[\<test_name1\>])

run(testscript=[\<test_name2\>])

To call **pyats run job**, use the following command in a Bash shell:

\$ **pyats run job \<job-file\> \--testbed \<testbed-file\>**

Schematically, the process of **pyats run job** can be shown as follows:

![Figure 23: PyATS Run Job
Process](./Lab_Guide-images/media/image40.png)

### Steps

Let's use **pyats job run** to execute tests from Task 9. PyATS job file
**task10_runtestsjob.py** has been pre-configured for this.

1.  Open **runtestsjob.py** file in Nano and check it (the structure is
    in accordance with the one shown above).

\$ **nano task10_runtestsjob.py**

2.  Exit Nano without saving, pressing:

**Ctrl + x**

3.  Execute the pyATS job file with the **pyats run job** command:

\$ **pyats run job task10_runtestsjob.py \--testbed pyats_testbed.yaml**

4.  After completion of the job, check the results:

\$ **pyats logs view**

5.  []{#_Ref68537462 .anchor}Google Chrome would be opened to show the
    last jobs run. Minimize Linux shell window.

Don't close Linux shell, otherwise, it will stop the local pyATS web
server.

Click the upper line in a list to open results of the last job run:

Figure 24: PyATS Log Viewer List of jobs run

![](./Lab_Guide-images/media/image41.png)

6.  Detailed results of the tests comprising the last run job would be
    shown (see [Figure 20](#_Ref68536446)).

**NOTE:** Pay special attention to the result of each test, which is
shown along with start time and run time of each test.

[]{#_Ref68536446 .anchor}Figure 25: PyATS Log Viewer Results Page

![](./Lab_Guide-images/media/image42.png)

7.  Click on the test **ping\[dest_ip=10.0.0.17\]** (see "1" on [Figure
    21](#_Ref68535983)), a detailed log from the execution of this test
    will be shown on the right side of the window (see "2").

8.  Click on the **PASSED** button for the test
    **ping\[dest_ip=10.0.0.17\]** (see "3" on [Figure
    21](#_Ref68535983)), ensure test passed message is shown (see "4").

[]{#_Ref68535983 .anchor}Figure 26: PyATS Log Viewer Ping Test Results

![](./Lab_Guide-images/media/image43.png)

You can open detailed results of the last job, without opening the list
of previous jobs, using the following command in shell:

\$ **pyats logs view -latest**

To test this option, follow the next steps.

9.  Maximize Linux shell, minimized in step [5](#_Ref68537462).

    Stop running pyATS web server:

    **Ctrl + C**

    Open the web page with the detailed results of the last job:

\$ **pyats logs view -latest**

Ensure detailed results of the tests comprising the last run job would
be shown right away.

10. Open Linux shell again, stop running pyATS web server:

    **Ctrl + C**

**What you should learn from this Scenario:**

**pyATS run** is a very handy tool and it's recommended that you use it
to run your pyATS tests.

You might also check the official documentation for the details at this
site:

<https://pubhub.devnetcloud.com/media/pyats/docs/cli/pyats_run.html#pyats-run-job>

![](./Lab_Guide-images/media/image44.png)

Josh is happy now, since he know how to demonstrate test results.

**This concludes Scenario 10.**

11. Run tests and compare results from XPRESSO dashboard

Value Proposition: In this last task, we will learn how to use XPRESSO
dashboard to run test job and compare test results. To simplify the
scenario basic configuration was already done in XPRESSO. Test Harness,
Execution Engine, Testbed and Job are pre-configured.

Due to security restrictions in dCloud on jumpbox, access to XPRESSO
dashboard is provided via RDP session to CentOS VM running XPRESSO.

### Steps

1.  Locate **XPRESSO.rdp** shortcut on the desktop of Workstation,
    double-click to start Remote Desktop Protocol (RDP) session to
    XPRESSO VM. Login with the following credentials (see [Figure
    22](#_Ref68562204)):

Username: **xpresso**

Password: **C1sco12345**

![](./Lab_Guide-images/media/image45.png)

If you are using AnyConnect VPN and have Microsoft RDP client installed,
you can connect directly from your PC via RDP to address XPRESSO VM (use
IP address: **192.168.134.50)**.

![[]{#_Ref68562204 .anchor}Figure 27: Login to XPRESSO VM via
RDP](./Lab_Guide-images/media/image46.png)

1.  Inside RDP session open Firefox from the desktop or Application menu
    on top of the screen. You should be automatically logged into
    XPRESSO dashboard and see Requests page:

![Figure 28: XPRESSO dashboard login
page](./Lab_Guide-images/media/image47.png)

If XPRESSO page is not opened automatically, open
<http://xpresso.dcloud-cisco.com> manually and login with credentials:

Username: **xpresso**

Password: **C1sco12345**

1.  From the menu icons on the left locate **Jobs** item and click on
    it:

![](./Lab_Guide-images/media/image48.png)

You will see pre-configured job **Ping_from_ASA** which executes
**task10_runtestsjob.py** script you've used in [Scenario
10](#_Toc48032952):

![Figure 29: XPRESSO Job
list](./Lab_Guide-images/media/image49.png)

1.  []{#_Ref68562886 .anchor}Hover mouse over the job row and you will
    see **Execute** icon on the right, click it:

![](./Lab_Guide-images/media/image50.png)

You will be presented with '*You are configuring a new group job
request*\' page where you can customize job run settings. Leave all
settings by default and click **Submit** button. Once done, job will be
submitted for execution.

On the bottom of the job execution page, you will see request item which
will go through the different stages: **PREPARING**, **QUEUING**,
**QUEUED**, **RUNNING**, **PASSED**, **ERRORED** or **FAILED**:

![Figure 30: Request execution
status](./Lab_Guide-images/media/image51.png)

1.  Click on the Request Item while job is running, you will see how
    pyATS is executing every tests defined in the job file one by one in
    real-time:

![](./Lab_Guide-images/media/image52.png)

**NOTE:** If you click on Request item while job is going through
**PREPARING**, **QUEUING**, **QUEUED** stages there would be no results
visible as job is not running yet. Once job transitions to **RUNNING**
stage, the page will be updated and you start getting test execution
results.

1.  Once job execution is completed, you will see the results, can check
    raw console output, job history with timestamps, download archive
    with results or compare test execution with another job run:

![Figure 31 Request
details](./Lab_Guide-images/media/image53.png)

1.  []{#_Ref68562887 .anchor}Let's introduce a network failure by
    connecting to **csr1000v-1** and shutting down interface
    **GigabitEthernet2**. From Admin Workstation launch Putty, login to
    **csr1000v-1** and execute commands:

> configure terminal
>
> interface gigabitEthernet 2
>
> shutdown

1.  Go back to XPRESSO dashboard and click on **Jobs** menu item:

![](./Lab_Guide-images/media/image48.png)

1.  Run **Ping_from_ASA** job again by repeating Steps
    [48](#_Ref68562886) - [7](#_Ref68562887). This time you will notice
    that one of the tests is failing:

![](./Lab_Guide-images/media/image54.png)

1.  Now let's compare job results. On the top of the page click on
    **Compare** button and check last job run that was successful with
    status **PASSED**:

![Figure 32: Compare request
results](./Lab_Guide-images/media/image55.png)

1.  You will see the summary of comparison for both job runs and a
    number of tests passed and failed:

![Figure 33 Result comparison
page](./Lab_Guide-images/media/image56.png)

Followed by detailed test to test comparison:

![](./Lab_Guide-images/media/image57.png)

1.  Hover mouse over the failing test line **ping\[dest_ip=10.0.0.13\]**
    and click **Testcase Diff** icon on the right to see the test result
    in diff format:

![](./Lab_Guide-images/media/image58.png)**Section diff** page will open and load
diff plugin:

![Figure 34 Results section
diff](./Lab_Guide-images/media/image59.png)

**NOTE:** Alternatively, you can compare test results by going to the
**Requests** page and selecting 2 requests for comparison as described
below (see steps [13](#_Ref68563279) - [16](#_Ref68563282)).

1.  []{#_Ref68563279 .anchor}Click on **Requests** menu item:

![](./Lab_Guide-images/media/image60.png)

1.  Select 2 requests - **PASSED** and **FAILED** and click **Compare**
    icon on the top right of the page. **Compare** icon will be visible
    only if you select exactly 2 items:

![](./Lab_Guide-images/media/image61.png)

1.  Select 2 results for comparison and click **Compare** icon. This
    additional step is required as Job can include several requests ran
    as Job Bundle:

![](./Lab_Guide-images/media/image62.png)

1.  []{#_Ref68563282 .anchor}You will be brought to the results
    comparison page:

![](./Lab_Guide-images/media/image56.png)

**This concludes Scenario 11.**

> **\**

# Conclusion

You and Josh have learned how to build your automated tests using the
pyATS framework.

These tools provide a wide variety of opportunities, and it's not hard
to start using them.

This lab has introduced you to real-world examples and, we hope, has
given you a head start on the automation of tests in your network.

The main points we wanted to emphasize in this lab include:

- Test automation for network operations is available today.

- It\'s easy to implement automation in your network, with little to no
  programming experience.

- pyATS is a rather simple and extensible framework for automation.

![](./Lab_Guide-images/media/image63.png)

Now Josh feels calmer, more cheerful and tomorrow he would have had time
for a cup of coffee.

Hope you have enjoyed our lab and will be happy too! Thank you for your
attention.

[^1]: <https://github.com/CiscoDevNet/virlutils>

[^2]: Serial number shown below is provided for example and would be
    different on equipment in a lab.
