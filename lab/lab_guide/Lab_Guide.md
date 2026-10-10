# pyATS Introduction: Automated Testing for Your Network

# Learning Objectives

During this lab, you will gain hands-on experience with pyATS, a vendor-agnostic Python framework for network automation and testing. You will learn how to build automated tests and apply pyATS concepts to real network workflows.

pyATS opens many opportunities for network automation, and you will quickly see that it is not difficult to begin using it effectively.

This lab introduces realistic, practical examples that you can use to start automating tests in your network environment.

By the end of this lab, you will be able to:

1. Create a testbed file.
1. Understand the main capabilities of the pyATS ecosystem.
1. Start writing automated tests for a network.

Throughout this lab, you will work with and learn the following features and concepts:

Module 1. Exploring the Lab Structure  
Module 2. Installing and Configuring pyATS  
Module 3. Exploring the pyATS Testbed File  
Module 4. Observing pyATS Capabilities with the CLI  
Module 5. Using Low-Code pyATS Blitz  
Module 6. Working with the pyATS Python Interactive Shell  
Module 7. Using pyATS in Python Scripts  
Module 8. Writing Python Test Scripts with pyATS AETest  
Module 9. Building pyATS Testcase Scripts  
Module 10. Viewing Test Results in a Browser  
Module 11. Useful pyATS Libraries  
Module 12. Configuring Network Devices with pyATS  
Module 13. Mock Devices and Simulations with pyATS  
Module 14. Integrating with Jinja2 Templates  
Module 15. pyATS with RESTCONF  
Module 16. Triggering pyATS Automation from a Webhook Alert  
Module 17. Integrating pyATS with a GitLab CI/CD Pipeline  

# Pre-requisites

This lab is designed for learners who already have a basic understanding of networking and scripting fundamentals. To get the most value from the exercises, you should be comfortable with the following:

- Basic to moderate Python concepts, such as variables, functions, loops, simple script structure, classes, and dictionaries
- Linux command-line operations such as navigating directories, reading files, and running commands
- IP networking fundamentals, including addressing, routing, and common protocols
- Basic device and lab troubleshooting concepts

No advanced Python experience is required. The lab provides command examples and step-by-step guidance throughout the exercises. Most tasks are designed to be approachable for beginners who are willing to practice and follow the provided instructions.

All commands used in this lab are included in the guide, so you can complete the exercises by copying and running the provided examples.

# What is pyATS and Genie

pyATS (Python Automated Test System) is an open-source, Python-based test automation and validation framework originally developed by Cisco for internal testing, scale, and regression validation. It acts as the core execution engine that manages testbeds, handles device connections, runs test cases, and processes pass/fail results.

Genie (also known as genielibs) is a comprehensive network operations library and software development kit built on top of pyATS. It adds network-specific intelligence—such as CLI command parsers, vendor-agnostic feature models, and operational state comparisons—to turn pyATS into a complete network automation and validation solution.

Key Features of pyATS

- Test Automation Engine: Provides the core framework to structure, scale, and execute automated test suites (sanity, regression, and pre/post-upgrade checks).
- Testbed Management: Uses a structured YAML file (testbed.yml) to define network inventory, device credentials, IP addresses, and connection protocols (such as SSH or CLI).
- Multi-Vendor Support: Works across diverse hardware and operating systems (including Cisco IOS-XE, IOS-XR, NX-OS, Arista EOS, Palo Alto PAN-OS, and FortiGate).

Key Features of Genie

- Structured Data Parsers: Contains over 1,000 built-in parsers that convert unstructured CLI text outputs (e.g., show version, show ip interface brief, show vlan) into clean, standardized JSON or Python dictionaries.
- Stateful Snapshots & Diffing (genie diff): Takes operational snapshots of the network before and after a change, automatically filtering out volatile data (like timestamps or counters) and highlighting real configuration or state differences.
- Vendor-Agnostic Models: Provides high-level object models (such as learning OSPF, BGP, or interfaces) so you can query or test network behavior across different vendor platforms using a unified code structure.
- Reusable Triggers & Verifications: Offers data-driven test cases designed to rapidly verify network resiliency and operational health without writing scripts from scratch.

# Modules

<details>
<summary>Module 1. Exploring the Lab Structure</summary>


**Objectives:** Understand the tools used in the lab and the overall lab structure.

This lab includes a Cisco Modeling Labs (CML) server that hosts the simulated network.

All lab tasks are performed on the Ubuntu-based pyATS server. You will use this server throughout the lab.

Other supporting servers include the app server and the networking stack server, which hosts applications such as GitLab, NetBox, and network monitoring software. You do not need to work on these servers.

### Network Diagram

The relevant lab devices used throughout this lab guide are labeled in the network topology shown.

![](./Lab_Guide-images/media/image4.png)

### Equipment Details

| Hostname | Credentials | IP address | Connection protocol |
| ---------- | ---------- | ---------- | ---------- |
| pyats   | Username: student<br>Password: netshark@123 | 10.10.202.2 | SSH   |
| P1     | Username: cisco<br>Password: cisco123       | 10.10.202.42       | SSH             |
| P2     | Username: cisco<br>Password: cisco123       | 10.10.202.43       | SSH             |
| P3     | Username: admin<br>Password: cisco123       | 10.10.202.44       | SSH             |
| DC1-NX9k001 | Username: cisco<br>Password: cisco123       | 10.10.202.7       | SSH             |
| DC1-CORE9k-001 | Username: cisco<br>Password: cisco123       | 10.10.202.11       | SSH             |
| NetBox | Username: admin<br>Password: admin       | 10.10.202.51:8000       | HTTP             |
| Gitlab | Username: student<br>Password: secret@123       | 10.10.202.51       | HTTP             |

### Files and Folders used in the lab

```
pyats-lab/
├── lab3
├── lab4
├── lab5
├── lab7
├── lab8
├── lab9a
├── lab9b
├── lab9c
├── lab9d
├── lab10
├── lab11b
├── lab12
├── lab13
├── lab14
├── lab15
├── lab16
├── lab17
├── lab_guide
│   └── Lab_Guide.html
├── testbed-withTopology.yaml
└── testbed.yaml
```

**Module Conclusion:**
In this module, you explored the lab environment, identified which servers and devices are used, and reviewed the network diagram, equipment details, and lab folder structure.

</details>

<details>
<summary>Module 2. Installing and Configuring pyATS</summary>


**Objectives:** Install pyATS on an Ubuntu machine and prepare the lab environment for script execution.

Throughout the lab, you will work inside a Python virtual environment. This approach provides several advantages over installing packages globally:

**Project Isolation**: Prevents Python packages from being installed system-wide and potentially affecting other tools or projects.

**Dependency Management**: Keeps the project self-contained and easier to reproduce by tracking package dependencies in a controlled environment.

You should run pyATS scripts from this virtual environment. The prompt prefix `(pyats)` as shown below indicates that you are currently inside the `pyats` virtual environment.
```shell
(pyats) student@pyats:~/pyats-lab$ 
```

### Steps

In this section, you will connect to the pyats server, create the Python environment, install pyATS, and confirm that pyATS is ready to use.

1.  Connect to the pyats as user `student`

    ```shell
    ssh student@10.10.202.2  # pyats server IP
    student@10.10.202.2's password: <use password in Equipment Details>

    student@pyats:~$ 
    ```

1.  Change to the directory that contains the lab files:
    ```shell
    student@pyats:~$ cd ~/pyats-lab

    student@pyats:~/pyats-lab$ 
    ```

1.  Create the `pyats` virtual environment
    ```shell
    student@pyats:~/pyats-lab$ python3 -m venv pyats
    ```

1.  Activate the `pyats` virtual environment and verify that the prompt `(pyats) student@pyats:` indicates that you are now inside the `pyats` virtual environment.
    ```shell
    student@pyats:~/pyats-lab$ source pyats/bin/activate

    (pyats) student@pyats:~/pyats-lab$ 
    ```

1.  Install pyATS inside virtual environment.

    ```shell
    (pyats) student@pyats:~/pyats-lab$ pip install pyats[full]
    ```

1.  Verify pyATS is installed successfully.

    ```shell
    (pyats) student@pyats:~/pyats-lab$ pyats version check

    You are currently running pyATS version: 26.9
    ```

1.  To avoid SSH connection issue due to changed RSA key, remove all SSH known hosts.
    ```shell
    rm -f ~/.ssh/known_hosts
    ```

1.  Hereafter, we will omit the prompt `(pyats) student@pyats:~/pyats-lab$` in the Steps.

**Module Conclusion:**
In this module, you created and activated a Python virtual environment, installed pyATS, and verified that the CLI was ready for use.

</details>

<details>
<summary>Module 3. Exploring the pyATS Testbed File</summary>


**Objective:** By the end of this module, you will be able to identify the main sections of a pyATS testbed file, explain how device connection details and credentials are represented, and load the required credentials into your terminal session without storing them in the testbed file.

For pyATS to interact with a network, it must know basic information such as management interfaces, IP addresses, and the connection protocol.

This information is stored in a YAML-formatted testbed file.

### Steps

The testbed YAML file for this lab has already been created and is named `testbed.yaml`. You will inspect its structure, identify the environment variables it uses for credentials, and prepare those variables for later pyATS commands.

1.  Change to the directory that contains the lab files:
    ```shell
    cd ~/pyats-lab
    ```

    **Note to students:** Confirm that the command prompt shows `~/pyats-lab` before continuing. The remaining commands in this module assume that this is the current directory.

1.  Display the pre-created `testbed.yaml` file:
    ```shell
    cat testbed.yaml
    ```

    Review the output and locate these sections:

    - `testbed`: names the lab and defines credentials shared by default.
    - `devices`: lists each device and its connection information.
    - `connections.cli`: specifies the management IP address and the `ssh` protocol.
    - `os`, `platform`, and `type`: describe the device for pyATS.

    **Note to students:** The values beginning with `%ENV{...}` are references to environment variables, not literal passwords. The `testbed` section credentials apply to devices by default; except device `P3` overrides them with its own credentials.

    The relevant structure should look like this:

    ```yaml
    testbed:
      name: pyATS Lab
      credentials:
        default:
          username: "%ENV{PYATS_USERNAME}"
          password: "%ENV{PYATS_PASSWORD}"
        enable:
          password: "%ENV{PYATS_PASSWORD}"
        line:
          password: "%ENV{PYATS_PASSWORD}"

    devices:
      P1:
        connections:
          cli:
            ip: 10.10.202.42
            protocol: ssh
        os: iosxr
        platform: xrv9k
        type: iosxr

      P2:
        connections:
          cli:
            ip: 10.10.202.43
            protocol: ssh
        os: iosxr
        platform: xrv9k
        type: iosxr

      P3:
        connections:
          cli:
            ip: 10.10.202.44
            protocol: ssh
        credentials:
          default:
            username: '%ENV{PYATS_USERNAME_ADMIN}'
            password: '%ENV{PYATS_PASSWORD_ADMIN}'
          enable:
            password: '%ENV{PYATS_PASSWORD_ADMIN}'
        os: iosxr
        platform: xrv9k
        type: iosxr
      DC1-CORE9k-001:
        connections:
          cli:
            ip: 10.10.202.11
            protocol: ssh
        os: iosxe
        platform: cat9k
        type: switch
      DC1-NX9k001:
        connections:
          cli:
            ip: 10.10.202.7
            protocol: ssh
        os: nxos
        platform: n9k
        type: switch
    ```

1.  Display the pre-created `.env` file that contains the credential variables used by the testbed:
    ```shell
    cat ~/pyats-lab/.env
    ```
    ```shell
    PYATS_USERNAME=cisco
    PYATS_PASSWORD=cisco123
    PYATS_USERNAME_ADMIN=admin
    PYATS_PASSWORD_ADMIN=cisco123
    ```

    **Note to students:** Treat this `.env` file as sensitive. In practice, do not commit this file to source control repositories, or share terminal output that contains them.

1.  Import the variables from `.env` into the current terminal session so that you can refer to the credentials by their variable names throughout this terminal session:
    ```shell
    export $(cat ~/pyats-lab/.env | xargs)
    ```

    Verify that the variables are available:
    ```shell
    echo $PYATS_USERNAME $PYATS_PASSWORD
    cisco cisco123

    echo $PYATS_USERNAME_ADMIN $PYATS_PASSWORD_ADMIN
    admin cisco123
    ```

    **Note to students:** `export` changes only the current shell session. If you open a new terminal, repeat this step before running commands that use the testbed. In a production environment, avoid echoing passwords; this output is included here only to confirm the lab setup.

<details>
<summary>Lab 3. Create Testbed from CSV and NetBox</summary>


**Objective:** By the end of this lab, you will be able to convert a CSV inventory into a pyATS testbed, validate the generated file, and use the NetBox API to generate a testbed that includes device and topology information.

For a large inventory, creating a testbed manually is time-consuming. Inventory systems or spreadsheets can provide device data in CSV format, and NetBox can provide the same data through its API. In this lab, you will compare both approaches and identify the information each generated testbed contains.

### Import from CSV Steps

1.  Prepare the lab environment and move to the Lab 3 directory:
    ```shell
    cd ~/pyats-lab
    source pyats/bin/activate
    export $(cat ~/pyats-lab/.env | xargs)

    cd ~/pyats-lab/lab3
    ```

1.  Display the source inventory file and review its column headings:
    ```shell
    cat devices.csv
    ```
    ```shell
    hostname,ip,protocol,os,platform,username,password,enable_password
    P1,10.10.202.42,ssh,iosxr,xrv9k,%ENV{PYATS_USERNAME},%ENV{PYATS_PASSWORD},%ENV{PYATS_PASSWORD}
    P2,10.10.202.43,ssh,iosxr,xrv9k,%ENV{PYATS_USERNAME},%ENV{PYATS_PASSWORD},%ENV{PYATS_PASSWORD}
    P3,10.10.202.44,ssh,iosxr,xrv9k,%ENV{PYATS_USERNAME_ADMIN},%ENV{PYATS_PASSWORD_ADMIN},%ENV{PYATS_PASSWORD_ADMIN}
    DC1-CORE9k-001,10.10.202.11,ssh,iosxe,cat9k,%ENV{PYATS_USERNAME},%ENV{PYATS_PASSWORD},%ENV{PYATS_PASSWORD}
    DC1-NX9k001,10.10.202.7,ssh,nxos,n9k,%ENV{PYATS_USERNAME},%ENV{PYATS_PASSWORD},%ENV{PYATS_PASSWORD}
    ```

    **Note to students:** The `hostname`, `ip`, `protocol`, `os`, and `platform` columns describe the device. The credential columns contain environment-variable references, so the CSV does not need to contain literal passwords.

1.  Convert `devices.csv` into a pyATS testbed named `testbed-fromCSV.yaml`:
    ```shell
    pyats create testbed file --path=devices.csv --output=testbed-fromCSV.yaml
    ```

    **Note to students:** This command creates a new file in the current directory. If the file already exists, the command may overwrite it, so inspect or preserve any previous version before rerunning the command.

1.  Validate the generated testbed file:
    ```shell
    pyats validate testbed testbed-fromCSV.yaml
    ```
    ```shell
    Loading testbed file: testbed-fromCSV.yaml
    --------------------------------------------------------------------------------

    Testbed Name:
        testbed-fromCSV

    Testbed Devices:
    .
    |-- DC1-CORE9k-001 [iosxe/cat9k]
    |-- DC1-NX9k001 [nxos/n9k]
    |-- P1 [iosxr/xrv9k]
    |-- P2 [iosxr/xrv9k]
    `-- P3 [iosxr/xrv9k]

    YAML Lint Messages
    ------------------

    Warning Messages
    ----------------
    - Device 'DC1-CORE9k-001' has no interface definitions
    - Device 'DC1-NX9k001' has no interface definitions
    - Device 'P1' has no interface definitions
    - Device 'P2' has no interface definitions
    - Device 'P3' has no interface definitions
    ```

    **Note to students:** The device-list output confirms that the file can be loaded. The interface messages are warnings, not validation failures; this CSV contains device connection data but no interface topology.

1.  Display the generated `testbed-fromCSV.yaml` file and compare it with the CSV source:

    ```shell
    cat testbed-fromCSV.yaml
    ```

    Check that all five devices are present and that their connection IP addresses, operating systems, and platforms match `devices.csv`.

    **Note to students:** CSV conversion creates device-level credential blocks and does not create a top-level `testbed` section with shared credentials. This file is for illustration only; use `~/pyats-lab/testbed.yaml` for the remaining labs.

    ```shell
    """
    This 'testbed-fromCSV.yaml' is for illustration only. We will not use this for the rest of the course.
    """

    devices:
      DC1-CORE9k-001:
        connections:
          cli:
            ip: 10.10.202.7
            protocol: ssh
        credentials:
          default:
            password: '%ENV{PYATS_PASSWORD}'
            username: '%ENV{PYATS_USERNAME}'
          enable:
            password: '%ENV{PYATS_PASSWORD}'
        os: iosxe
        platform: cat9k
        type: iosxe
      DC1-NX9k001:
        connections:
          cli:
            ip: 10.10.202.11
            protocol: ssh
        credentials:
          default:
            password: '%ENV{PYATS_PASSWORD}'
            username: '%ENV{PYATS_USERNAME}'
          enable:
            password: '%ENV{PYATS_PASSWORD}'
        os: nxos
        platform: n9k
        type: nxos
      P1:
        connections:
          cli:
            ip: 10.10.202.42
            protocol: ssh
        credentials:
          default:
            password: '%ENV{PYATS_PASSWORD}'
            username: '%ENV{PYATS_USERNAME}'
          enable:
            password: '%ENV{PYATS_PASSWORD}'
        os: iosxr
        platform: xrv9k
        type: iosxr
      P2:
        connections:
          cli:
            ip: 10.10.202.43
            protocol: ssh
        credentials:
          default:
            password: '%ENV{PYATS_PASSWORD}'
            username: '%ENV{PYATS_USERNAME}'
          enable:
            password: '%ENV{PYATS_PASSWORD}'
        os: iosxr
        platform: xrv9k
        type: iosxr
      P3:
        connections:
          cli:
            ip: 10.10.202.44
            protocol: ssh
        credentials:
          default:
            password: '%ENV{PYATS_PASSWORD_ADMIN}'
            username: '%ENV{PYATS_USERNAME_ADMIN}'
          enable:
            password: '%ENV{PYATS_PASSWORD_ADMIN}'
        os: iosxr
        platform: xrv9k
        type: iosxr
    ```


### Import from NetBox Steps

1.  Prepare the lab environment and move to the Lab 3 directory:
    ```shell
    cd ~/pyats-lab
    source pyats/bin/activate
    export $(cat ~/pyats-lab/.env | xargs)

    cd ~/pyats-lab/lab3
    ```

    **Note to students:** Keep the NetBox token and credential variables private. Use the pre-created `.env` values for the default testbed credentials.

1.  Create a NetBox API token. A NetBox instance pre-populated with sample inventory is available.

    1.  Login to NetBox
        ```shell
        http://10.10.202.51:8000
        Username: admin
        Password: <see Equipment Details>
        ```
        ![](./Lab_Guide-images/media/netbox-login.png)

    1.  Goto API Tokens page
        ```shell
        Upper right corner > admin > API Tokens
        ```
        ![](./Lab_Guide-images/media/netbox-api_token_button.png)

    1.  Add a token and select **Create**. Use the default token settings for this lab.
        ![](./Lab_Guide-images/media/netbox-add_token.png)

    1.  Use your curser to select and copy the newly created token (DO NOT use the "Copy" button which includes the word "Bearer", only copy the token string eg. nbt_xxxxxx). The token value is shown only once, so keep it available for the next step and do not commit it to a file.
        ![](./Lab_Guide-images/media/netbox-copy_token.png)

1.  Store the NetBox connection values in temporary environment variables and generate `testbed-netbox.yaml`:

    ```shell
    export NETBOX_URL="http://10.10.202.51:8000"
    export NETBOX_TOKEN=<paste the token here>

    pyats create testbed netbox --netbox-url="$NETBOX_URL" --user-token="$NETBOX_TOKEN" --filter "site=training-lab" --def_user="%ENV{PYATS_USERNAME}" --def_pass="%ENV{PYATS_PASSWORD}" --def_enable="%ENV{PYATS_PASSWORD}" --topology --output testbed-netbox.yaml
    ```

    **Note to students:** The `--def_user`, `--def_pass`, and `--def_enable` options store environment-variable references in the generated file rather than literal credentials. The `--topology` option adds links and interface information from NetBox.
    ```shell
    Begin retrieving data from netbox...
    Configuring testbed default credentials.
    Configuring testbed default enable password.
    Retrieving associated data for DC1-CORE9k-001...
    Retrieving associated data for DC1-NX9k001...
    Retrieving associated data for P1...
    Retrieving associated data for P2...
    Retrieving associated data for P3...
    Testbed file generated:
    testbed-netbox.yaml
    ```
1.  Validate the newly created `testbed-netbox.yaml` file:
    ```shell
    pyats validate testbed testbed-netbox.yaml
    ```
    ```shell
    Loading testbed file: testbed-netbox.yaml
    --------------------------------------------------------------------------------

    Testbed Name:
        testbed-netbox

    Testbed Devices:
    .
    |-- DC1-CORE9k-001 [iosxe/iosxe]
    |   `-- GigabitEthernet0/0
    |-- DC1-NX9k001 [nxos/nxos]
    |   `-- mgmt0
    |-- P1 [iosxr/iosxr]
    |   |-- GigabitEthernet0/0/0/0 ----------> cable_num_1
    |   `-- MgmtEth0/RP0/CPU0/0
    |-- P2 [iosxr/iosxr]
    |   |-- GigabitEthernet0/0/0/0 ----------> cable_num_1
    |   |-- GigabitEthernet0/0/0/5 ----------> cable_num_2
    |   `-- MgmtEth0/RP0/CPU0/0
    `-- P3 [iosxr/iosxr]
        |-- GigabitEthernet0/0/0/4 ----------> cable_num_2
        `-- MgmtEth0/RP0/CPU0/0

    YAML Lint Messages
    ------------------

    ```

    **Note to students:** Confirm that the output includes all five devices and the expected interface or link definitions. An empty warning section indicates that the generated YAML passed the validator.

1.  Display the generated NetBox testbed for comparison with the CSV-generated file:

    ```shell
    cat testbed-netbox.yaml
    ```

    **Note to students:** Compare the two files generated by CSV and Netbox. The NetBox-generated testbed should include a top-level testbed definition and topology data since they are defined in Netbox, while the CSV-generated file contains only the device inventory.

**Module Conclusion:**
In this lab, you learned how to create and validate pyATS testbeds from CSV inventory and NetBox, and how NetBox can add topology and interface information.

</details>

</details>

<details>
<summary>Module 4. Observing pyATS Capabilities with the CLI</summary>


**Objectives:** Use pyATS CLI commands such as `parse`, `learn`, and `diff` directly from the Linux shell to inspect, compare, and validate network state without writing Python code.

**pyats parse**
- Converts raw text output, such as `show version`, into structured JSON data.
- Makes CLI output easier to read and process in scripts.

**pyats learn**
- Gathers operational state for features such as OSPF, BGP, and interfaces across devices.
- Runs the required show commands automatically in the background.
- Saves a structured snapshot of the network state to a file.

**pyats diff**
- Compares two structured data files to identify exact state changes.
- Highlights additions, modifications, and deletions.
- Helps verify network health before and after a change.

<details>
<summary>Lab 4. pyATS CLI Basics</summary>


### Steps

In this lab, you will use the pyATS CLI to parse device output, learn network features, and compare operational states before and after an interface failure.

1.  Goto the lab folder, activate the `pyats` virtual environment and read `export` the environment variables:
    ```shell
    cd ~/pyats-lab
    source pyats/bin/activate
    export $(cat ~/pyats-lab/.env | xargs)

    cd ~/pyats-lab/lab4
    ```

1.  Collect device information when things are working:

    1.  Run `pyATS parse` CLI command
        ```shell
        pyats parse "show interface" --devices P1 --testbed-file ~/pyats-lab/testbed.yaml --output parse-work
        ```
        ```
        100%|███████████████████████████████████████████████████████████████████████████████| 1/1 [00:01<00:00,  1.69s/it]
        +==============================================================================+
        | Genie Parse Summary for P1                                                   |
        +==============================================================================+
        |  Connected to P1                                                             |
        |  -  Log: parse-work/connection_P1.txt                                        |
        |------------------------------------------------------------------------------|
        |  Parsed command 'show interface'                                             |
        |  -  Parsed structure: parse-work/P1_show-interface_parsed.txt                |
        |  -  Device Console:   parse-work/P1_show-interface_console.txt               |
        |------------------------------------------------------------------------------|
        ```
    1.  Note the newly created folder `parse-work` and its files.
        ```shell
        ls -1 parse-work
        ```
        ```shell
        P1_show-interface_console.txt
        P1_show-interface_parsed.txt
        connection_P1.txt
        ```

    1.  Run `pyATS learn` CLI command for feature OSPF:
        ```shell
        pyats learn ospf --devices P1 --testbed-file ~/pyats-lab/testbed.yaml --output learn-work
        ```
        ```
        Learning '['ospf']' on devices '['P1']'
        100%|███████████████████████████████████████████████████████████████████████████████| 1/1 [00:14<00:00, 14.06s/it]
        +==============================================================================+
        | Genie Learn Summary for device P1                                            |
        +==============================================================================+
        |  Connected to P1                                                             |
        |  -   Log: learn-work/connection_P1.txt                                       |
        |------------------------------------------------------------------------------|
        |  Learnt feature 'ospf'                                                       |
        |  -  Ops structure:  learn-work/ospf_iosxr_P1_ops.txt                         |
        |  -  Device Console: learn-work/ospf_iosxr_P1_console.txt                     |
        |==============================================================================|
        ```

    1.  Note the newly created folder `learn-work` and its files.
        ```shell
        ls -1 learn-work
        ```
        ```shell
        connection_P1.txt
        ospf_iosxr_P1_console.txt
        ospf_iosxr_P1_ops.txt
        ```

1.  Simulate an interface failure on `P1`:
    1.  From another terminal, SSH to `P1`, disable interface `GigabitEthernet0/0/0/0` 
        ```shell
        ssh cisco@10.10.202.42
        ```
        ```shell
        RP/0/RP0/CPU0:P1(config)#int GigabitEthernet0/0/0/0
        RP/0/RP0/CPU0:P1(config-if)#shut
        RP/0/RP0/CPU0:P1(config-if)#commit
        ```
        Keep this terminal in the device config mode for later access.

1.  Collect device information when things are failed:

    1.  Run `pyATS parse` CLI command
        ```shell
        pyats parse "show interface" --devices P1 --testbed-file ~/pyats-lab/testbed.yaml --output parse-failed
        ```

    1.  Note the newly created folder `parse-failed` and its files.
        ```shell
        ls -1 parse-failed
        ```
        ```shell
        P1_show-interface_console.txt
        P1_show-interface_parsed.txt
        connection_P1.txt
        ```

    1.  Run `pyATS learn` CLI command for feature OSPF:
        ```shell
        pyats learn ospf --devices P1 --testbed-file ~/pyats-lab/testbed.yaml --output learn-failed
        ```

    1.  Note the newly created folder `learn-failed` and its files.
        ```shell
        ls -1 learn-failed
        ```
        ```shell
        connection_P1.txt
        ospf_iosxr_P1_console.txt
        ospf_iosxr_P1_ops.txt
        ```

1.  Observe the folders and the files created.
    ```shell
    tree
    ```
    ```shell
    ├── learn-failed  # created with 'pyats learn' command after interface shutdown
    │   ├── connection_P1.txt
    │   ├── ospf_iosxr_P1_console.txt
    │   └── ospf_iosxr_P1_ops.txt
    ├── learn-work    # created with 'pyats learn' command when interface is up
    │   ├── connection_P1.txt
    │   ├── ospf_iosxr_P1_console.txt
    │   └── ospf_iosxr_P1_ops.txt
    ├── parse-failed  # created with 'pyats parse' command after interface shutdown
    │   ├── P1_show-interface_console.txt
    │   ├── P1_show-interface_parsed.txt
    │   └── connection_P1.txt
    └── parse-work    # created with 'pyats parse' command when interface is up
        ├── P1_show-interface_console.txt
        ├── P1_show-interface_parsed.txt
        └── connection_P1.txt
    ```

1.  Have pyATS find the differences:

    1.  Now we can have pyATS compare the difference between `work` and `failed`  
        Run `pyATS diff` for parsed commands:
        ```shell
        pyats diff parse-work parse-failed
        ```
        ```
        1it [00:00, 138.56it/s]
        +==============================================================================+
        | Genie Diff Summary between directories parse-work/ and parse-failed/         |
        +==============================================================================+
        |  File: P1_show-interface_parsed.txt                                          |
        |   - Diff can be found at ./diff_P1_show-interface_parsed.txt                 |
        |------------------------------------------------------------------------------|
        ```

    1.  Review the diff output for `parse` comparing before and after the interface shutdown.
        ```shell
        cat diff_P1_show-interface_parsed.txt
        ```
        ```shell
        --- parse-work/P1_show-interface_parsed.txt
        +++ parse-failed/P1_show-interface_parsed.txt
        GigabitEthernet0/0/0/0:

        ...

        - enabled: True
        + enabled: False

        ...

        - line_protocol: up
        + line_protocol: administratively down
        - oper_status: up
        + oper_status: administratively down
        ```

    1.  Next, run `pyATS diff` for learned states:
        ```shell
        pyats diff learn-work learn-failed
        ```
        ```
        1it [00:00, 356.33it/s]
        +==============================================================================+
        | Genie Diff Summary between directories learn-work/ and learn-failed/         |
        +==============================================================================+
        |  File: ospf_iosxr_P1_ops.txt                                                 |
        |   - Diff can be found at ./diff_ospf_iosxr_P1_ops.txt                        |
        |------------------------------------------------------------------------------|
        ```

    1.  Review the diff output for `learn` comparing before and after the interface shutdown.

        ```shell
        cat diff_ospf_iosxr_P1_ops.txt
        ```
        ```shell
        --- learn-work/ospf_iosxr_P1_ops.txt
        +++ learn-failed/ospf_iosxr_P1_ops.txt
        info:
          vrf:
          default:
            address_family:
            ipv4:
              instance:
              1:
                areas:
                0.0.0.0:
                  interfaces:
                  GigabitEthernet0/0/0/0:
        -           enable: True
        +           enable: False
        -           neighbors:
        -            1.0.100.4:
        -             address: 1.100.7.2
        -             bdr_ip_addr: 0.0.0.0
        -             dead_timer: 00:00:32
        -             dr_ip_addr: 0.0.0.0
        -             neighbor_router_id: 1.0.100.4
        -             state: full
        -             statistics:
        -              nbr_event_count: 6
        -              nbr_retrans_qlen: 0
        -           passive: False
        ```

1.  Don't forget to enable the device `P1` interface.

    1.  In the other terminal still inside config mode:
        ```shell
        RP/0/RP0/CPU0:P1(config-if)#no shut
        RP/0/RP0/CPU0:P1(config-if)#commit
        RP/0/RP0/CPU0:P1(config-if)#end
        RP/0/RP0/CPU0:P1#
        RP/0/RP0/CPU0:P1#exit
        Connection to 10.10.202.42 closed.
        ```

**Module Conclusion:** In this module, you learned how to use the pyATS CLI to parse device command output, learn OSPF operational state, and compare before-and-after snapshots with `pyats diff`.

</details>

</details>

<details>
<summary>Module 5. Using Low-Code pyATS Blitz</summary>


**Objectives:** Learn how to create low-code, YAML-based automation with pyATS Blitz to perform state validation, trigger network actions, and verify recovery behavior on devices without writing Python code.

**pyATS Blitz** is a YAML-driven execution framework that allows you to automate end-to-end network validation workflows using simple trigger files. It is designed for engineers who want to test connectivity, device behavior, and recovery logic quickly and consistently without building a full Python script.

### Core Benefits

*   **Zero Python required**
    *   Write test logic in simple, readable YAML files that are easy to review and maintain.
*   **Rapid test creation**
    *   Chain actions such as `connect`, `configure`, `parse`, `learn`, and `execute` into a single workflow definition.
*   **Built-in validation**
    *   Automatically check whether the configuration was applied correctly and whether the expected network state has been reached.
*   **Repeatable testcases**
    *   Share and reuse test templates across teams and environments with minimal modification.

<details>
<summary>Lab 5. Blitz Testcases</summary>


In this lab, you will review example Blitz trigger files, run simple and advanced reachability checks, and observe how pyATS uses loops, variables, conditions, device targeting, and parallel execution to validate expected behavior.

### Simple Ping Testcase
This testcase performs a basic ping test from a device to a target IP address to verify reachability.

### Steps

1.  Set up the lab environment.
    ```shell
    cd ~/pyats-lab
    source pyats/bin/activate
    export $(cat ~/pyats-lab/.env | xargs)

    cd ~/pyats-lab/lab5
    ```

1.  Examine the sample Blitz testcase in the trigger datafile `PingTest-simpleBlitz.yaml`.
    This YAML defines a Blitz testcase named `PingTest`. Its `verify_ping` section runs `ping 10.10.202.1` on device `P1` and checks that the output includes `Success rate is 100 percent`. The check passes when the expected text is found; otherwise, the testcase fails.
    ```shell
    cat PingTest-simpleBlitz.yaml
    ```
    ```yaml
    # pyats run genie --testbed-file ../testbed.yaml --trigger-datafile PingTest-simpleBlitz.yaml --trigger-uids "PingTest" --devices P1

    PingTest:
      source:
        pkg: genie.libs.sdk
        class: triggers.blitz.blitz.Blitz

      test_sections:
        # 1. Simply ping an IP
        - verify_ping:
          - execute:
              device: P1
              command: ping 10.10.202.1
              include:
                - 'Success rate is 100 percent'
    ```

    Note that this Blitz workflow does not require Python programming. For more details on building trigger datafiles, refer to the **pyATS Blitz reference** in the Genie documentation: https://developer.cisco.com/docs/genie-docs/ (see the section **"pyATS Blitz"**).

1.  Run the Blitz testcase `PingTest-simpleBlitz.yaml`.
    ```shell
    pyats run genie --testbed-file ../testbed.yaml --trigger-datafile PingTest-simpleBlitz.yaml --trigger-uids "PingTest" --devices P1
    ```

1.  Observe the testcase output.
    ```shell
    2026-08-25T22:56:03: %EASYPY-INFO: +------------------------------------------------------------------------------+
    2026-08-25T22:56:03: %EASYPY-INFO: |                             Task Result Details                              |
    2026-08-25T22:56:03: %EASYPY-INFO: +------------------------------------------------------------------------------+
    2026-08-25T22:56:03: %EASYPY-INFO: Task-1: genie_testscript                                                   PASSX
    2026-08-25T22:56:03: %EASYPY-INFO: |-- common_setup                                                           PASSX
    2026-08-25T22:56:03: %EASYPY-INFO: |   |-- connect                                                           PASSED
    2026-08-25T22:56:03: %EASYPY-INFO: |   |-- configure                                                        SKIPPED
    2026-08-25T22:56:03: %EASYPY-INFO: |   |-- configuration_snapshot                                            PASSED
    2026-08-25T22:56:03: %EASYPY-INFO: |   |-- save_bootvar                                                       PASSX
    2026-08-25T22:56:03: %EASYPY-INFO: |   |-- learn_system_defaults                                             PASSED
    2026-08-25T22:56:03: %EASYPY-INFO: |   |-- initialize_traffic                                               SKIPPED
    2026-08-25T22:56:03: %EASYPY-INFO: |   `-- PostProcessor-1                                                   PASSED
    2026-08-25T22:56:03: %EASYPY-INFO: |-- PingTest.P1                                                           PASSED
    2026-08-25T22:56:03: %EASYPY-INFO: |   `-- verify_ping                                                       PASSED
    2026-08-25T22:56:03: %EASYPY-INFO: |       |-- STEP 1: Starting action execute on device 'P1'                PASSED
    2026-08-25T22:56:03: %EASYPY-INFO: |       |-- STEP 1.1: Executing 'ping 10.10.202.1' on 'P1'                PASSED
    2026-08-25T22:56:03: %EASYPY-INFO: |       `-- STEP 1.1.1: Verify that 'Success rate is 100 percent' i...    PASSED
    2026-08-25T22:56:03: %EASYPY-INFO: `-- common_cleanup                                                        PASSED
    2026-08-25T22:56:03: %EASYPY-INFO:     |-- verify_configuration_snapshot                                     PASSED
    2026-08-25T22:56:03: %EASYPY-INFO:     |-- stop_traffic                                                     SKIPPED
    2026-08-25T22:56:03: %EASYPY-INFO:     `-- PostProcessor-1                                                   PASSED
    ```

### Advanced Ping and Traceroute Testcase
This testcase performs a more advanced validation that combines ping checks and conditional traceroute logic across multiple devices to a target IP address.

1.  Examine the advanced Blitz testcase in the trigger datafile `PingTest-advanceBlitz.yaml`.
    ```shell
    cat PingTest-advanceBlitz.yaml
    ```

1.  Run the Blitz testcase `PingTest-advanceBlitz.yaml`.
    ```shell
    pyats run genie --testbed-file ../testbed.yaml --trigger-datafile PingTest-advanceBlitz.yaml --trigger-uids "PingTracerouteTest" --devices P1 P2
    ```

1.  Observe the testcase output.

    ```shell
    2026-08-25T23:00:40: %EASYPY-INFO: +------------------------------------------------------------------------------+
    2026-08-25T23:00:40: %EASYPY-INFO: |                             Task Result Details                              |
    2026-08-25T23:00:40: %EASYPY-INFO: +------------------------------------------------------------------------------+
    2026-08-25T23:00:40: %EASYPY-INFO: Task-1: genie_testscript                                                   PASSX
    2026-08-25T23:00:40: %EASYPY-INFO: |-- common_setup                                                           PASSX
    2026-08-25T23:00:40: %EASYPY-INFO: |   |-- connect                                                           PASSED
    2026-08-25T23:00:40: %EASYPY-INFO: |   |-- configure                                                        SKIPPED
    2026-08-25T23:00:40: %EASYPY-INFO: |   |-- configuration_snapshot                                            PASSED
    2026-08-25T23:00:40: %EASYPY-INFO: |   |-- save_bootvar                                                       PASSX
    2026-08-25T23:00:40: %EASYPY-INFO: |   |-- learn_system_defaults                                             PASSED
    2026-08-25T23:00:40: %EASYPY-INFO: |   |-- initialize_traffic                                               SKIPPED
    2026-08-25T23:00:40: %EASYPY-INFO: |   `-- PostProcessor-1                                                   PASSED
    2026-08-25T23:00:40: %EASYPY-INFO: |-- PingTracerouteTest.P3                                                 PASSED
    2026-08-25T23:00:40: %EASYPY-INFO: |   |-- verify_ping                                                       PASSED
    2026-08-25T23:00:40: %EASYPY-INFO: |   |   |-- STEP 1: Executing actions in the loop concurrently            PASSED
    2026-08-25T23:00:40: %EASYPY-INFO: |   |   |-- STEP 1.1: STEP 1.1                                            PASSED
    2026-08-25T23:00:40: %EASYPY-INFO: |   |   `-- STEP 1.2: STEP 1.2                                            PASSED
    2026-08-25T23:00:40: %EASYPY-INFO: |   `-- send_traceroute                                                   PASSED
    2026-08-25T23:00:40: %EASYPY-INFO: |       |-- STEP 1: Executing actions in the loop concurrently            PASSED
    2026-08-25T23:00:40: %EASYPY-INFO: |       |-- STEP 1.1: STEP 1.1                                            PASSED
    2026-08-25T23:00:40: %EASYPY-INFO: |       `-- STEP 1.2: STEP 1.2                                            PASSED
    2026-08-25T23:00:40: %EASYPY-INFO: `-- common_cleanup                                                        PASSED
    2026-08-25T23:00:40: %EASYPY-INFO:     |-- verify_configuration_snapshot                                     PASSED
    2026-08-25T23:00:40: %EASYPY-INFO:     |-- stop_traffic                                                     SKIPPED
    2026-08-25T23:00:40: %EASYPY-INFO:     `-- PostProcessor-1                                                   PASSED
    ```

**Module Conclusion:**
In this module, you learned to define Blitz tests in YAML and use them to verify reachability with ping and traceroute, including workflows that target multiple devices and run actions concurrently.

---

### At this point, you have used pyATS to gather device information and run automated test cases without writing Python code. If your goal is to collect operational data from the network or build simple validation workflows with pyATS Blitz, you have already covered the essentials. If you do not want to write Python code, this is enough to get started.

### However, if you need more advanced automation and deeper validation, using pyATS with Python is the best option.

### Continue to the next section to learn how to use pyATS in Python.

---

</details>

</details>

<details>
<summary>Module 6. Working with the pyATS Python Interactive Shell</summary>


**Objectives:** Explore pyATS capabilities through the Python interactive shell and learn how to prototype commands and data structures before writing automation scripts.

pyATS includes an interactive shell for developing tests. It is launched from the Bash shell as follows:
```shell
pyats shell --testbed-file <testbed_file_name>
```
We will refer to this environment as the "pyATS shell" throughout this guide.

Let's begin by using the pyATS shell with `testbed.yaml`, which we reviewed in the previous scenario.

The following pyATS methods will be used in this scenario:

- pyATS connect
- pyATS execute
- pyATS parse
- pyATS learn
- pyATS diff


### Steps

In this section, you will launch the pyATS shell, inspect the available devices, and begin interacting with the testbed object directly from Python.

1.  Go to the lab folder, activate the `pyats` virtual environment, and export the environment variables:
    ```shell
    cd ~/pyats-lab
    source pyats/bin/activate
    export $(cat ~/pyats-lab/.env | xargs)
    ```

1.  Enter the following command to launch the pyATS shell and point it to the YAML testbed file. After about 10 seconds, the interactive shell opens and you can begin entering Python code.
    ```shell
    pyats shell --testbed-file ~/pyats-lab/testbed.yaml
    ```

1.  The output should look similar to the following example (the Python version may differ):
    ```shell
    Welcome to pyATS Interactive Shell
    ==================================
    Python 3.12.3 (main, Jun 19 2026, 12:46:00) [GCC 13.3.0]

    >>> from genie.testbed import load
    >>> testbed = load('testbed.yaml')
    -------------------------------------------------------------------------------            
    >>> 
    ```

1.  Check the devices included in the lab testbed.

    ```shell
    testbed.devices
    ```
    ```shell
    TopologyDict({'P1': <Device P1 at 0x7b053cdd70e0>, 'P2': <Device P2 at 0x7b05399292b0>, 'P3': <Device P3 at 0x7b053992bbc0>, 'DC1-CORE9k-001': <Device DC1-CORE9k-001 at 0x7b05399291f0>, 'DC1-NX9k001': <Device DC1-NX9k001 at 0x7b0539929130>})
    ```

1.  Create variables to reference the devices more easily:

    ```
    nx = testbed.devices['DC1-NX9k001']
    cat = testbed.devices['DC1-CORE9k-001']
    ```

1.  Connect to the devices from the pyATS shell:
    ```
    nx.connect()
    cat.connect()
    ```

1.  If you encountered this error.
    ```shell
    @@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@
    @    WARNING: REMOTE HOST IDENTIFICATION HAS CHANGED!     @
    @@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@
    IT IS POSSIBLE THAT SOMEONE IS DOING SOMETHING NASTY!
    Someone could be eavesdropping on you right now (man-in-the-middle attack)!
    It is also possible that a host key has just been changed.
    The fingerprint for the RSA key sent by the remote host is
    SHA256:+a0rsvb0zU+m8JgyRyNy5d9XflPXqhlKoamawnZsagw.
    Please contact your system administrator.
    Add correct host key in /home/student/.ssh/known_hosts to get rid of this message.
    Offending RSA key in /home/student/.ssh/known_hosts:24
      remove with:
      ssh-keygen -f '/home/student/.ssh/known_hosts' -R '10.10.202.11'
    Host key for 10.10.202.11 has changed and you have requested strict checking.
    Host key verification failed.
    ```

    1.  To fix the above error, exit the pyATS shell
        ```python
        exit()
        ```

    1.  Clear the old key as suggested in the error message.
        ```shell
        ssh-keygen -f '/home/student/.ssh/known_hosts' -R '10.10.202.11'
        ```

    1.  Restart from Step 2.

1.  Collect raw output from the devices.

    1. Collect the output of `show inventory` from the devices.
        ```
        nx.execute('show inventory')
        cat.execute('show inventory')
        ```

    1.  Review the returned output from each command. Note that the output is returned as plain text, which is a Python string object:
        ```shell
        nx.execute('show inventory')

        2026-08-31 20:48:02,700: %UNICON-INFO: +++ DC1-NX9k001 with via 'cli': executing command 'show inventory' +++
        show inventory
        NAME: "Chassis",  DESCR: "Nexus9000 C9300v Chassis"              
        PID: N9K-C9300v          ,  VID:     ,  SN: 9EQIODGKJAM          

        NAME: "Slot 1",  DESCR: "Nexus 9000v 64 port Ethernet Module"   
        PID: N9K-X9364v          ,  VID:     ,  SN: 9WNESY4YI5R          

        NAME: "Slot 27",  DESCR: "Nexus 9000v 64 port Ethernet Module"   
        PID: N9K-vSUP            ,  VID:     ,  SN: 9URNEXHLYVG          

        DC1-NX9k001# 
        'NAME: "Chassis",  DESCR: "Nexus9000 C9300v Chassis"              \r\nPID: N9K-C9300v          ,  VID:     ,  SN: 9EQIODGKJAM          \r\n\r\nNAME: "Slot 1",  DESCR: "Nexus 9000v 64 port Ethernet Module"   \r\nPID: N9K-X9364v          ,  VID:     ,  SN: 9WNESY4YI5R          \r\n\r\nNAME: "Slot 27",  DESCR: "Nexus 9000v 64 port Ethernet Module"   \r\nPID: N9K-vSUP            ,  VID:     ,  SN: 9URNEXHLYVG'
        ```

        ```shell
        cat.execute('show inventory')

        2026-08-31 20:48:45,980: %UNICON-INFO: +++ DC1-CORE9k-001 with via 'cli': executing command 'show inventory' +++
        show inventory
        NAME: "Switch 1", DESCR: "Catalyst 9000 UADP 8 Port Virtual Switch"
        PID: C9KV-UADP-8P      , VID: V01  , SN: CMLUADP    

        NAME: "Switch 1", DESCR: "Catalyst 9000 UADP 8 Port Virtual Switch"
        PID: C9KV-UADP-8P      , VID: V01  , SN: CMLUADP    


        DC1-CORE9k-001#
        'NAME: "Switch 1", DESCR: "Catalyst 9000 UADP 8 Port Virtual Switch"\r\nPID: C9KV-UADP-8P      , VID: V01  , SN: CMLUADP    \r\n\r\nNAME: "Switch 1", DESCR: "Catalyst 9000 UADP 8 Port Virtual Switch"\r\nPID: C9KV-UADP-8P      , VID: V01  , SN: CMLUADP'
        ```

1.  Collect structured data using the `parse` method.

    1.  Run the `parse` command to convert the device output into a Python dictionary that stores the device data as key-value pairs.
        ```python
        out = nx.parse('show inventory')
        ```

    1.  The variable `out` contains the parsed output as a Python dictionary. It is not very readable when printed directly.

        ```python
        print(out)
        ```
        ```python
        {'name': {'Chassis': {'description': 'Nexus9000 C9300v Chassis', 'slot': 'None', 'pid': 'N9K-C9300v', 'serial_number': '9EQIODGKJAM'}, 'Slot 1': {'description': 'Nexus 9000v 64 port Ethernet Module', 'slot': '1', 'pid': 'N9K-X9364v', 'serial_number': '9WNESY4YI5R'}, 'Slot 27': {'description': 'Nexus 9000v 64 port Ethernet Module', 'slot': '27', 'pid': 'N9K-vSUP', 'serial_number': '9URNEXHLYVG'}}}
        ```

    1.  To make the print out more readable, we can use the Python `pprint` module to display the collected output in a cleaner, more readable format.
        ```python
        from pprint import pprint
        ```

    1.  Review the parsed data using the `pprint` method for easier readability.

        ```python
        pprint(out)
        ```
        ```python
        {'name': {'Chassis': {'description': 'Nexus9000 C9300v Chassis',
                              'pid': 'N9K-C9300v',
                              'serial_number': '9EQIODGKJAM',
                              'slot': 'None'},
                  'Slot 1': {'description': 'Nexus 9000v 64 port Ethernet Module',
                            'pid': 'N9K-X9364v',
                            'serial_number': '9WNESY4YI5R',
                            'slot': '1'},
                  'Slot 27': {'description': 'Nexus 9000v 64 port Ethernet Module',
                              'pid': 'N9K-vSUP',
                              'serial_number': '9URNEXHLYVG',
                              'slot': '27'}}}
        ```

    1.  Turning device output into structured data is one of the core problems pyATS and Genie help network automation engineers solve. Instead of searching unstructured CLI text, you can access values by key, compare device state before and after a change, and validate expected conditions in scripts. This makes automation easier to read, less dependent on fragile text matching, and reusable across supported devices and commands. For example, retrieve the chassis serial number using its key path:
        ```python
        print(out['name']['Chassis']['serial_number'])
        9EQIODGKJAM
        ```

1.  Collect feature state using the `parse` method and compare the state before and after a change using the `findDiff` method from the Diff utility.

    1.  Run the `parse` command to capture the state of a feature such as OSPF into a Python dictionary.
        ```python
        int_before = nx.parse('show interface')
        ```

    1.  Inspect the collected output to understand the structure of the Python dictionary.
        ```python
        pprint(int_before)
        ```

    1.  Simulate an interface failure on `DC1-NX9k001`:
        1.  Open a second terminal, SSH to the pyats, and then SSH to `DC1-NX9k001`.
            ```shell
            ssh cisco@10.10.202.7
            ```

        1.  On `DC1-NX9k001`, disable interface `Ethernet1/1`.
            ```shell
            DC1-NX9k001# configure terminal 
            DC1-NX9k001(config)# interface Ethernet1/1
            DC1-NX9k001(config-if)# shutdown 
            ```
            Keep this terminal open in configuration mode so that you can restore the interface later.

        1.  Return to the pyATS terminal and collect the state after the failure.

    1.  In the pyATS shell, run the `parse` method again to capture the state after the interface failure.
        ```python
        int_after = nx.parse('show interface')
        ```

    1.  Import the PyATS Diff package.
        ```python
        from genie.utils.diff import Diff

    1.  Compare the before-and-after state to identify the changes and troubleshoot the issue.
        ```python
        diff = Diff(int_before, int_after)
        diff.findDiff()
        ```

        ```python
        print(diff)

         Ethernet1/1:
        - admin_state: up
        + admin_state: down
        ...
        ```

1.  Exit the pyATS shell.

    ```python
    exit()
    ```

1.  Remember to re-enable the `DC1-NX9k001` interface after the exercise.

    1.  In the second terminal, which is still in configuration mode, re-enable the interface:
        ```shell
        DC1-NX9k001(config-if)# no shut
        DC1-NX9k001(config-if)# end
        DC1-NX9k001# exit
        ```

For supported parsers of each OS, goto https://developer.cisco.com/docs/genie-docs/ see the section **"Available Parsers"**

![](./Lab_Guide-images/media/genie-parsers_list.png)

**Module Conclusion:**
In this module, you practiced connecting to testbed devices from the pyATS shell, collecting raw and parsed command output, inspecting structured data, and comparing interface state before and after a change.

</details>

<details>
<summary>Module 7. Using pyATS in Python Scripts</summary>


**Objectives:** Use the knowledge gained from the previous module to write a script that collects the output of `show inventory` from each device in the testbed. The script saves the results to the file `inventory_outputs.txt` created by `lab7_script.py`.

<details>
<summary>Lab 7. Collecting Device Inventory with a pyATS Python Script</summary>


### Steps

In this lab, you will use the pyATS shell to inspect the testbed object and then build a simple Python script that connects to all devices and stores the output of `show inventory` in a file.

1.  Go to the lab folder, activate the `pyats` virtual environment, and load the environment variables:
    ```shell
    cd ~/pyats-lab
    source pyats/bin/activate
    export $(cat ~/pyats-lab/.env | xargs)

    cd ~/pyats-lab/lab7
    ```

1.  Open the pyATS shell and inspect the testbed before running the final script.
    ```shell
    pyats shell --testbed-file ~/pyats-lab/testbed.yaml
    ```
    
1.  Print the testbed devices.
    ```python
    print(testbed.devices)
    ```
1.  Check the output.
    ```python
    TopologyDict({'P1': <Device P1 at 0x76bc7e3e85c0>, 'P2': <Device P2 at 0x76bc7af24e90>, 'P3': <Device P3 at 0x76bc7af24ec0>, 'DC1-CORE9k-001': <Device DC1-CORE9k-001 at 0x76bc7b3aef00>, 'DC1-NX9k001': <Device DC1-NX9k001 at 0x76bc7af24f50>})
    ```

    **NOTE:** As shown in the previous output, `Device` objects are stored as dictionary values in a `TopologyDict` object, and the device names are used as dictionary keys.


1.  Paste the following snippet into the pyATS shell:
    1.  Copy and paste the code into the pyATS shell:

        This loop checks every device in the testbed and processes only IOS XE and NX-OS devices. For each selected device, it prints identifying information, connects with connection logging disabled, runs `show inventory`, and prints the command output.
        ```python
        for device_name, device in testbed.devices.items():
          if device.os == 'iosxe' or device.os == 'nxos':
            print('#########################')
            print(f'#####device_name = {device_name}, device = {device}')
            print(f'#####device_name = {device_name}, device_object_type = {type(device)}')
            device.connect(log_stdout=False)
            print('#####Output:')
            out = device.execute('show inventory')
            print(f'{out}')
        ```

    1.  Press the `Enter` key again to execute the code block.

        `Enter`

    1.  Check the result of this code. Each device should return output from the `show inventory` command. For example:
        ```python
        ...
        #########################
        #####device_name = DC1-NX9k001, device = Device DC1-NX9k001, type switch
        ...

        #####Output:
        NAME: "Chassis",  DESCR: "Nexus9000 C9300v Chassis"              
        PID: N9K-C9300v          ,  VID:     ,  SN: 9EQIODGKJAM          

        NAME: "Slot 1",  DESCR: "Nexus 9000v 64 port Ethernet Module"   
        PID: N9K-X9364v          ,  VID:     ,  SN: 9WNESY4YI5R          

        NAME: "Slot 27",  DESCR: "Nexus 9000v 64 port Ethernet Module"   
        PID: N9K-vSUP            ,  VID:     ,  SN: 9URNEXHLYVG
        ```

    1.  Exit the pyATS shell.  

        ```python
        exit()
        ```

1.  Examine the prepared script `lab7_script.py`.
    ```shell
    cat lab7_script.py
    ```

1.  Before diving into the details of the code, review the function summary below.

    The script `lab7_script.py` contains the following Python functions:
    | Function | Purpose |
    | --- | --- |
    | `main()` | Calls `collect_device_commands()`. |
    | `collect_device_commands(testbed, command_to_gather, output_filename)` | Performs the main work: iterates over the devices, connects to each device, collects the requested command output, and writes it to a file. |
    | `write_commands_to_file(abs_filename, command_output)` | Writes command output to a file. |
    
    **NOTE:** To keep the script simple, the testbed filename is hard-coded in `main()`:
    ```python
    testbed_filename = '/home/student/pyats-lab/testbed.yaml'
    ```
    In later scripts, the testbed filename will be passed as a script parameter.

    **NOTE:** The `log_stdout=False` option in the `device.connect` call:
    ```python
    device.connect(log_stdout=False)
    ```
    It disables console logging for the entire connection session to that device until the device is disconnected or `log_stdout` is set back to `True`.

    For scripts that collect many command outputs, this is usually preferred because it reduces noisy console output.

1.  Now run the script:
    ```shell
    python lab7_script.py
    ```

    ```shell
    2026-08-12 21:03:23,200 - lab7_script.py - INFO - filename: /home/student/pyats-lab/lab7/inventory_outputs.txt
    2026-08-12 21:03:23,200 - lab7_script.py - INFO - Starting to collect output of the commands
    2026-08-31 22:08:57,099 - lab7_script.py - INFO - Connected ok: DC1-CORE9k-001
    2026-08-31 22:09:00,790 - lab7_script.py - INFO - Connected ok: DC1-NX9k001
    ```

1.  Confirm that a new file, `inventory_outputs.txt`, has been created and check the timestamp.
    ```shell
    ls -l inventory_outputs.txt
    ```
    Sample output in Bash shell:
    ```shell
    -rw-rw-r-- 1 student student    0 Jul 30 21:50 inventory_outputs.txt
    ```
1.  Check content of inventory_outputs.txt file.
    ```shell
    cat inventory_outputs.txt
    ```
    ```shell
    NAME: "Switch 1", DESCR: "Catalyst 9000 UADP 8 Port Virtual Switch"
    PID: C9KV-UADP-8P      , VID: V01  , SN: CMLUADP    

    NAME: "Switch 1", DESCR: "Catalyst 9000 UADP 8 Port Virtual Switch"
    PID: C9KV-UADP-8P      , VID: V01  , SN: CMLUADP
    ####
    NAME: "Chassis",  DESCR: "Nexus9000 C9300v Chassis"              
    PID: N9K-C9300v          ,  VID:     ,  SN: 9EQIODGKJAM          

    NAME: "Slot 1",  DESCR: "Nexus 9000v 64 port Ethernet Module"   
    PID: N9K-X9364v          ,  VID:     ,  SN: 9WNESY4YI5R          

    NAME: "Slot 27",  DESCR: "Nexus 9000v 64 port Ethernet Module"   
    PID: N9K-vSUP            ,  VID:     ,  SN: 9URNEXHLYVG
    ####
    ```

**Module Conclusion:** In this module, you learned how to connect to selected devices from Python, run `show inventory`, and save command output to a file.

</details>

</details>

<details>
<summary>Module 8. Writing Python Test Scripts with pyATS AETest</summary>


**Objectives:** Write your first Python-based pyATS test script. This script connects to all devices in the testbed and prints the connection results. If all connections are successful, the test passes; otherwise, it fails. This lab also introduces the structure of a pyATS test script.

A pyATS test script is a Python file that uses the pyATS library.

The structure of a pyATS test script is modular and straightforward.

Each script is organized into three major sections, represented as Python classes:

- **Common Setup:** The first section of the test script. It runs at the beginning and performs setup tasks required by the script.
- **Testcase(s):** Individual units of testing. Each testcase is independent of the others.
- **Common Cleanup:** The final section. It runs at the end and performs cleanup tasks.

Each of these sections is further divided into smaller subsections, which are Python methods of the class.

**NOTE:** A script may include one Common Setup section and one Common Cleanup section, while also containing multiple testcases.

<details>
<summary>Lab 8. A Simple pyATS Test Script</summary>


### Steps

1.  Goto the lab folder, activate the `pyats` virtual environment and read the environment variables:
    ```shell
    cd ~/pyats-lab
    source pyats/bin/activate
    export $(cat ~/pyats-lab/.env | xargs)

    cd ~/pyats-lab/lab8
    ```

1.  Let's verify our first test script. Display the file `lab8_script.py` and observe its structure:
    ```
    cat lab8_script.py
    ```

1.  Pay special attention to the following part of the code. Whereas it's not related to only this task, it will help you understand the logging capabilities of pyATS that would be used in other tasks in this lab:
    ```python
    # Import of pyATS logging banner
    from pyats.log.utils import banner

    ...

    # This section sets up logging (ensure the log.level is the same or higher than
    # level of log.info where banner is used)

    global log
    log = logging.getLogger(__name__)
    log.setLevel(logging.INFO)
    ...

    # Use pyATS logging banner to format the output
    log.info(banner(f"Connect to device '{device.name}'"))
    ```
1.  When the pyATS logging banner is used, the following format of message would be shown in the output of the test.

    ```shell
    2026-08-31T22:16:30: %SCRIPT-INFO: +------------------------------------------------------------------------------+
    2026-08-31T22:16:30: %SCRIPT-INFO: |                      Connect to device 'DC1-CORE9k-001'                      |
    2026-08-31T22:16:30: %SCRIPT-INFO: +------------------------------------------------------------------------------+
    ```

    **NOTE:** The pyATS logging banner itself does not perform logging, and instead only performs style formatting of its input messages. Hence, the `log.info(banner("logging message"))` construction is used in the code for logging.

    Since the banner is logged with INFO logging level, it's required to set logging level up to INFO (default is WARNING):
    ```python
    log.setLevel(logging.INFO)
    ```
1.  Let's look at the main contents of this example.

    Python class `common_setup` which is inherited from `aetest.CommonSetup` represents the major section "Common Setup" (see the following illustration). The Python class `common_setup` is where initializations and preparations before the actual script's testcases should be performed. For this reason, code in class `common_setup` is always run first, before all the testcases.

    Refer to the description of the code of this Python class shown below:
    ```python
    class common_setup(aetest.CommonSetup):
        @aetest.subsection
        def establish_connections(self, pyats_testbed):
            # Pass testbed file into class method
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
    ```
    The following code is used to load testbed file from filename specified as command-line option (`--testbed` is a command line key, `dest` -- specifies name of object that would represent testbed file in code):
    ```python
    if __name__ == '__main__':
        parser = argparse.ArgumentParser()
        # Load testbed file which is passed as command-line argument
        parser.add_argument('--testbed', dest='pyats_testbed',
                            type=load)
        args, unknown = parser.parse_known_args()
        aetest.main(**vars(args))
    ```

1.  Let's run our first test script. This test script will try to connect to all the devices in the testbed and print the results of these attempts:
    ```shell
    python lab8_script.py --testbed ~/pyats-lab/testbed.yaml
    ```

1.  Upon finishing the test script, pyATS generates a report of Success/Failed testcases, the `common_setup` section is also treated as the testcase with subsection `establish_connections`. Since all the devices are reachable, the testcases should finish successfully (PASSED). Refer to the following illustration.

    ```shell
    2026-08-31T22:28:07: %AETEST-INFO: +------------------------------------------------------------------------------+
    2026-08-31T22:28:07: %AETEST-INFO: |                               Detailed Results                               |
    2026-08-31T22:28:07: %AETEST-INFO: +------------------------------------------------------------------------------+
    2026-08-31T22:28:07: %AETEST-INFO:  SECTIONS/TESTCASES                                                      RESULT   
    2026-08-31T22:28:07: %AETEST-INFO: --------------------------------------------------------------------------------
    2026-08-31T22:28:07: %AETEST-INFO: .
    2026-08-31T22:28:07: %AETEST-INFO: |-- common_setup                                                          PASSED
    2026-08-31T22:28:07: %AETEST-INFO: |   `-- establish_connections                                             PASSED
    2026-08-31T22:28:07: %AETEST-INFO: |-- MyTestcase                                                            PASSED
    2026-08-31T22:28:07: %AETEST-INFO: |   |-- prepare_testcase                                                  PASSED
    2026-08-31T22:28:07: %AETEST-INFO: |   |-- verify_something                                                  PASSED
    2026-08-31T22:28:07: %AETEST-INFO: |   `-- clean_testcase                                                    PASSED
    2026-08-31T22:28:07: %AETEST-INFO: `-- common_cleanup                                                        PASSED
    2026-08-31T22:28:07: %AETEST-INFO:     `-- disconnect_from_devices                                           PASSED
    ```

**Module Conclusion:**
In this module, you learned the structure of a pyATS AETest script, how Common Setup, testcases, and Common Cleanup organize a test run, and how to load a testbed from a command-line argument and verify device connections.

</details>

</details>

<details>
<summary>Module 9. Building pyATS Testcase Scripts</summary>


**Objectives:** Explore several pyATS Python testcase labs and learn how to validate device state and behavior using structured automation.

<details>
<summary>Lab 9a. Verifying Log Messages</summary>


**Objectives:** Verify that no ERROR or WARN messages are present in the logs on devices in the testbed.

The high-level logic of this testcase is as follows:

- Connect to each device in the testbed.
- Collect the output of `show logging | i ERROR|WARN`.
- If the output contains any text, the device has ERROR or WARN messages and the test should fail. Otherwise, the test should pass.

### Steps

Before creating the testcase, generate an ERROR log message on `DC1-CORE9k-001` and ensure that `DC1-NX9k001` has no logging entries.

1.  Generate an ERROR log message on `DC1-CORE9k-001`.

    1.  Connect to the device:
        ```
        ssh cisco@10.10.202.11
        ```
    1.  Create a test ERROR message and then exit:
        ```
        DC1-CORE9k-001#send log 'Test ERROR message for pyATS'
        DC1-CORE9k-001#exit

        ```

1.  Ensure `DC1-NX9k001` has no logging messages.

    1.  Connect to `DC1-NX9k001`:
        ```
        ssh cisco@10.10.202.7
        ```

    1.  Clear any existing log entries.
        ```
        DC1-NX9k001# clear logging logfile
        DC1-NX9k001# exit
        ```


1.  Go to the lab folder, activate the `pyats` virtual environment, and load the environment variables:
    ```shell
    cd ~/pyats-lab
    source pyats/bin/activate
    export $(cat ~/pyats-lab/.env | xargs)

    cd ~/pyats-lab/lab9a
    ```

1.  Open the pyATS shell to experiment with the log-checking logic.
    ```shell
    pyats shell --testbed-file ~/pyats-lab/testbed.yaml
    ```
1.  Input the following code into pyATS shell:
    ```python
    core = testbed.devices['DC1-CORE9k-001']
    nx = testbed.devices['DC1-NX9k001']
    core.connect()
    nx.connect()
    ```
1.  Let's verify whether there are any errors or warning messages in the logs:
    ```python
    out1 = core.execute('show logging | i ERROR|WARN')
    ```
    There is our generated test log message in `DC1-CORE9k-001`.
    ```python
    >>> out1 = core.execute('show logging | i ERROR|WARN')

    2026-08-31 22:59:36,592: %UNICON-INFO: +++ DC1-CORE9k-001 with via 'cli': executing command 'show logging | i ERROR|WARN' +++
    show logging | i ERROR|WARN
    *Aug 31 22:54:12.181: %SYS-7-USERLOG_DEBUG: Message from tty1(user id: cisco): 'Test ERROR message for pyATS'
    DC1-CORE9k-001#
    ```
    ```python
    out2 = nx.execute('show logging | i ERROR|WARN')
    ```
    There is no log message in `DC1-NX9k001` since we have cleared all the logs.
    ```python
    >>> out2 = nx.execute('show logging | i ERROR|WARN')

    2026-08-31 23:04:15,362: %UNICON-INFO: +++ DC1-NX9k001 with via 'cli': executing command 'show logging | i ERROR|WARN' +++
    show logging | i ERROR|WARN
    DC1-NX9k001# 
    ```
    **NOTE:** The output for DC1-NX9k001 should be empty.

1.  To check whether there is an empty or non-empty output, we will use the Python `len()` built-in function, which returns the length of the given string. If the collected output is empty, then `len()` of the output will be 0, otherwise, the result will be greater than 0.

    Input into pyATS shell:
    ```python
    len(out1)
    109
    ```
    The resulting length is greater than 0, which means the output from DC1-CORE9k-001 is not empty:

    Input into pyATS shell:
    ```python
    len(out2)
    0
    ```
    The resulting length is 0, means output from DC1-NX9k001 is empty:

1.  Exit pyATS shell.

    ```python
    exit()
    ```

1.  Examine the file `lab9a1_script.py`:
    ```shell
    cat lab9a1_script.py
    ```

    Note the followings:
    
    1.  This file reuses the `establish_connections(self, pyats_testbed)` method to make connections to all devices in the testbed.

        ```python
        @aetest.subsection
        def establish_connections(self, pyats_testbed):
            """
            Establishes connections to all devices in testbed
            :param testbed:
            :return:
            """

            device_list = []
            for device in pyats_testbed.devices.values():
              if device.os == 'iosxe' or device.os == 'nxos':
                log.info(banner(
                    f"Connect to device '{device.name}'"))
                try:
                    device.connect(log_stdout=False)
                except errors.ConnectionError:
                    self.failed(f"Failed to establish "
                                f"connection to '{device.name}'")
                device_list.append(device)
            # Pass list of devices to testcases
            self.parent.parameters.update(dev=device_list)
        ```
    
    1.  Pay special attention to the method `self.parent.parameters.update(dev=device_list)`, located at the end of the establish_connections(self, pyats_testbed) method.

        Where `self.parent.parameters` is an attribute of class `aetest`, and `aetest` is the class from which all the testcase classes and `MyCommonSetup` class are inherited from:
        ```python
        class MyCommonSetup(aetest.CommonSetup):
        ...

        class VerifyLogging(aetest.Testcase):
        ...
        ```
        Using `self.parent.parameters` attribute arguments can be passed between different classes.

        As an example, in the class `MyCommonSetup`, we store all the devices from the variable `device_list` in the parameter `parameters['dev']`.
        ```python
        self.parent.parameters.update(dev=device_list)
        ```
        Then we can access all the devices in class VerifyLogging, using the method `self.parent.parameters['dev']`.


    1.  This code `device.connect(log_stdout=False)`, inside `class MyCommonSetup` > `def establish_connections`, disables all logging to a screen for the whole connection session.
    
        ```python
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
                  if device.os == 'iosxe' or device.os == 'nxos':
                    log.info(banner(
                        f"Connect to device '{device.name}'"))
                    try:
                        device.connect(log_stdout=False)  # disables all logging to a screen for the whole connection session
                    except errors.ConnectionError:
                        self.failed(f"Failed to establish "
                                    f"connection to '{device.name}'")
                    device_list.append(device)
                # Pass list of devices to testcases
                self.parent.parameters.update(dev=device_list)
        ```

    1.  Because the device was connected with `device.connect(log_stdout=False)`, its command output is not shown by default. Call `any_device.log_user(enable=True)` to display the `show logging | i ERROR|WARN` command output in the test log.

        Pay special attention to the code in class `VerifyLogging`, which is used to implement the approach that has been tested using the pyATS shell: if length of output is greater than zero, it means that output contains ERROR or WARN message. Testcase should be marked as Failed in this case.


        ```python
        class VerifyLogging(aetest.Testcase):
            ...
            @aetest.test
            def error_logs(self):
                any_device = self.parent.parameters['dev'][0]
                any_device.log_user(enable=True)  # overrides the device.connect(log_stdout=False)
                output = any_device.execute('show logging | i ERROR|WARN')

                if len(output) > 0:  # if length of output is greater than zero, it means that output contains ERROR or WARN message
                    self.failed('Found ERROR in log, review logs first')
                else:
                    pass
        ```


    1.  Note that the Setup section of the test case is not used, therefore `pass` is written in this function. We will use the Setup section of the test case later when we execute the `show logging | i ERROR|WARN` command on multiple devices.
        ```python
        @aetest.setup
        def setup(self):
            pass
        ```

1. Execute the test script `lab9a1_script.py` and check the results section.
    ```shell
    python lab9a1_script.py --testbed ~/pyats-lab/testbed.yaml 
    ```

    The Testcase `error_log` will run only for one device. Scroll above the results section and you will see to which device is related to this output.
    ```shell
    *Oct  8 21:23:18.632: %SYS-7-USERLOG_DEBUG: Message from tty1(user id: cisco): 'Test ERROR message for pyATS'
    DC1-CORE9k-001#
    ```

    ```shell
    +++ DC1-CORE9k-001 with via 'cli': executing command 'show logging | i ERROR|WARN' +++
    show logging | i ERROR|WARN
    *Oct  8 21:23:18.632: %SYS-7-USERLOG_DEBUG: Message from tty1(user id: cisco): 'Test ERROR message for pyATS'
    DC1-CORE9k-001#
    2026-10-08T21:55:48: %AETEST-ERROR: Failed reason: Found ERROR in log, review logs first
    2026-10-08T21:55:48: %AETEST-INFO: The result of section error_logs is => FAILED
    2026-10-08T21:55:48: %AETEST-INFO: The result of testcase VerifyLogging is => FAILED
    2026-10-08T21:55:48: %AETEST-INFO: +------------------------------------------------------------------------------+
    2026-10-08T21:55:48: %AETEST-INFO: |                               Detailed Results                               |
    2026-10-08T21:55:48: %AETEST-INFO: +------------------------------------------------------------------------------+
    2026-10-08T21:55:48: %AETEST-INFO:  SECTIONS/TESTCASES                                                      RESULT   
    2026-10-08T21:55:48: %AETEST-INFO: --------------------------------------------------------------------------------
    2026-10-08T21:55:48: %AETEST-INFO: .
    2026-10-08T21:55:48: %AETEST-INFO: |-- common_setup                                                          PASSED
    2026-10-08T21:55:48: %AETEST-INFO: |   `-- establish_connections                                             PASSED
    2026-10-08T21:55:48: %AETEST-INFO: `-- VerifyLogging                                                         FAILED
    2026-10-08T21:55:48: %AETEST-INFO:     |-- setup                                                             PASSED
    2026-10-08T21:55:48: %AETEST-INFO:     `-- error_logs                                                        FAILED
    2026-10-08T21:55:48: %AETEST-INFO: +------------------------------------------------------------------------------+
    2026-10-08T21:55:48: %AETEST-INFO: |                                   Summary                                    |
    2026-10-08T21:55:48: %AETEST-INFO: +------------------------------------------------------------------------------+
    2026-10-08T21:55:48: %AETEST-INFO:  Number of ABORTED                                                            0 
    2026-10-08T21:55:48: %AETEST-INFO:  Number of BLOCKED                                                            0 
    2026-10-08T21:55:48: %AETEST-INFO:  Number of ERRORED                                                            0 
    2026-10-08T21:55:48: %AETEST-INFO:  Number of FAILED                                                             1 
    2026-10-08T21:55:48: %AETEST-INFO:  Number of PASSED                                                             1 
    2026-10-08T21:55:48: %AETEST-INFO:  Number of PASSX                                                              0 
    2026-10-08T21:55:48: %AETEST-INFO:  Number of SKIPPED                                                            0 
    2026-10-08T21:55:48: %AETEST-INFO:  Total Number                                                                 2 
    2026-10-08T21:55:48: %AETEST-INFO:  Success Rate                                                             50.0% 
    2026-10-08T21:55:48: %AETEST-INFO: --------------------------------------------------------------------------------
    ```

    We have learned how to run a testcase for only one device, now we need to get familiar with the **aetest.loop** method, which will let us repeat an elementary test case (written for one device) for every device in the testbed.

1. Examine the file `lab9a2_script.py`.
    ```shell
    cat lab9a2_script.py
    ```
    Here we will learn dynamic loops, which will create loops based on information that is only available during a script run.

    This approach is helpful if we don't want to hardcode device names inside our testcase, but want to dynamically load devices from testbed file and run testcases across them.

1. Pay special attention to the code in `error_logs` method. It receives `device` object as an argument on input and collects the command from this **device**.
    ```python
    @aetest.test
    def error_logs(self, device):
        output = device.execute('show logging | i ERROR|WARN')

        if len(output) > 0:
            self.failed('Found ERROR in log, review logs first')
        else:
            pass
    ```

1. Next, check the `setup(self)` method of class `VerifyLogging`. Method `setup(self)` is used to load all the devices from the testbed and to run the `error_logs` method for each device.
    ```python
    @aetest.setup
    def setup(self):
        devices = self.parent.parameters['dev']
        aetest.loop.mark(self.error_logs, device=devices)
    ```

    **NOTE:** `aetest.loop.mark()` instructs method `self.error_logs` to take an argument for input variable `device`, one-by-one from the devices list and run a testcase for each device separately.

1. Execute the test script; testcase `error_logs` will run for all the devices in the testbed:
    ```shell
    python lab9a2_script.py --testbed ~/pyats-lab/testbed.yaml
    ```
1. Check the `VerifyLogging` results section. The test for `DC1-NX9k001` should pass, whereas for `DC1-CORE9k-001` should fail, because it has error messages in the logs.
    ```shell
    2026-10-08T22:06:50: %AETEST-INFO: +------------------------------------------------------------------------------+
    2026-10-08T22:06:50: %AETEST-INFO: |                            Starting common setup                             |
    2026-10-08T22:06:50: %AETEST-INFO: +------------------------------------------------------------------------------+
    2026-10-08T22:06:50: %AETEST-INFO: +------------------------------------------------------------------------------+
    2026-10-08T22:06:50: %AETEST-INFO: |                  Starting subsection establish_connections                   |
    2026-10-08T22:06:50: %AETEST-INFO: +------------------------------------------------------------------------------+
    2026-10-08T22:06:50: %SCRIPT-INFO: +------------------------------------------------------------------------------+
    2026-10-08T22:06:50: %SCRIPT-INFO: |                      Connect to device 'DC1-CORE9k-001'                      |
    2026-10-08T22:06:50: %SCRIPT-INFO: +------------------------------------------------------------------------------+
    2026-10-08T22:07:00: %SCRIPT-INFO: +------------------------------------------------------------------------------+
    2026-10-08T22:07:00: %SCRIPT-INFO: |                       Connect to device 'DC1-NX9k001'                        |
    2026-10-08T22:07:00: %SCRIPT-INFO: +------------------------------------------------------------------------------+
    2026-10-08T22:07:03: %AETEST-INFO: The result of subsection establish_connections is => PASSED
    2026-10-08T22:07:03: %AETEST-INFO: The result of common setup is => PASSED
    2026-10-08T22:07:03: %AETEST-INFO: +------------------------------------------------------------------------------+
    2026-10-08T22:07:03: %AETEST-INFO: |                       Starting testcase VerifyLogging                        |
    2026-10-08T22:07:03: %AETEST-INFO: +------------------------------------------------------------------------------+
    2026-10-08T22:07:03: %AETEST-INFO: +------------------------------------------------------------------------------+
    2026-10-08T22:07:03: %AETEST-INFO: |                            Starting section setup                            |
    2026-10-08T22:07:03: %AETEST-INFO: +------------------------------------------------------------------------------+
    2026-10-08T22:07:03: %AETEST-INFO: The result of section setup is => PASSED
    2026-10-08T22:07:03: %AETEST-INFO: +------------------------------------------------------------------------------+
    2026-10-08T22:07:03: %AETEST-INFO: |    Starting section error_logs[device=Device_DC1-CORE9k-001,_type_switch]    |
    2026-10-08T22:07:03: %AETEST-INFO: +------------------------------------------------------------------------------+
    2026-10-08T22:07:03: %AETEST-ERROR: Failed reason: Found ERROR in log, review logs first
    2026-10-08T22:07:03: %AETEST-INFO: The result of section error_logs[device=Device_DC1-CORE9k-001,_type_switch] is => FAILED
    2026-10-08T22:07:03: %AETEST-INFO: +------------------------------------------------------------------------------+
    2026-10-08T22:07:03: %AETEST-INFO: |     Starting section error_logs[device=Device_DC1-NX9k001,_type_switch]      |
    2026-10-08T22:07:03: %AETEST-INFO: +------------------------------------------------------------------------------+
    2026-10-08T22:07:08: %AETEST-INFO: The result of section error_logs[device=Device_DC1-NX9k001,_type_switch] is => PASSED
    2026-10-08T22:07:08: %AETEST-INFO: The result of testcase VerifyLogging is => FAILED
    2026-10-08T22:07:08: %AETEST-INFO: +------------------------------------------------------------------------------+
    2026-10-08T22:07:08: %AETEST-INFO: |                               Detailed Results                               |
    2026-10-08T22:07:08: %AETEST-INFO: +------------------------------------------------------------------------------+
    2026-10-08T22:07:08: %AETEST-INFO:  SECTIONS/TESTCASES                                                      RESULT   
    2026-10-08T22:07:08: %AETEST-INFO: --------------------------------------------------------------------------------
    2026-10-08T22:07:08: %AETEST-INFO: .
    2026-10-08T22:07:08: %AETEST-INFO: |-- common_setup                                                          PASSED
    2026-10-08T22:07:08: %AETEST-INFO: |   `-- establish_connections                                             PASSED
    2026-10-08T22:07:08: %AETEST-INFO: `-- VerifyLogging                                                         FAILED
    2026-10-08T22:07:08: %AETEST-INFO:     |-- setup                                                             PASSED
    2026-10-08T22:07:08: %AETEST-INFO:     |-- error_logs[device=Device_DC1-CORE9k-001,_type_switch]             FAILED
    2026-10-08T22:07:08: %AETEST-INFO:     `-- error_logs[device=Device_DC1-NX9k001,_type_switch]                PASSED
    2026-10-08T22:07:08: %AETEST-INFO: +------------------------------------------------------------------------------+
    2026-10-08T22:07:08: %AETEST-INFO: |                                   Summary                                    |
    2026-10-08T22:07:08: %AETEST-INFO: +------------------------------------------------------------------------------+
    2026-10-08T22:07:08: %AETEST-INFO:  Number of ABORTED                                                            0 
    2026-10-08T22:07:08: %AETEST-INFO:  Number of BLOCKED                                                            0 
    2026-10-08T22:07:08: %AETEST-INFO:  Number of ERRORED                                                            0 
    2026-10-08T22:07:08: %AETEST-INFO:  Number of FAILED                                                             1 
    2026-10-08T22:07:08: %AETEST-INFO:  Number of PASSED                                                             1 
    2026-10-08T22:07:08: %AETEST-INFO:  Number of PASSX                                                              0 
    2026-10-08T22:07:08: %AETEST-INFO:  Number of SKIPPED                                                            0 
    2026-10-08T22:07:08: %AETEST-INFO:  Total Number                                                                 2 
    2026-10-08T22:07:08: %AETEST-INFO:  Success Rate                                                             50.0% 
    2026-10-08T22:07:08: %AETEST-INFO: --------------------------------------------------------------------------------
    ```


</details>

<details>
<summary>Lab 9b. Verifying Service Contract Coverage</summary>


**Objectives:** Validate that each device serial number in the testbed is included in the list of serial numbers covered by the service contract. This ensures that a TAC case can be opened if a production issue occurs.

The high-level logic of this testcase is as follows:

- Connect to each device in the testbed.
- Parse the output of **show inventory** to find each device serial number (SN).
- Verify that each SN appears in the service contract list.

### Steps

1.  Goto the lab folder, activate the `pyats` virtual environment and read the environment variables:
    ```shell
    cd ~/pyats-lab
    source pyats/bin/activate
    export $(cat ~/pyats-lab/.env | xargs)

    cd ~/pyats-lab/lab9b
    ```

1.  Let's use the pyATS shell to check our idea.
    ```shell
    pyats shell --testbed-file ~/pyats-lab/testbed.yaml
    ```
1.  Input the following code into pyATS shell:
    ```python
    core = testbed.devices['DC1-CORE9k-001']
    nx = testbed.devices['DC1-NX9k001']
    core.connect()
    nx.connect()
    ```

1.  pyATS uses the `parse` method to collect the output of different show commands and parses it into a structured format (Python dictionary). Let's collect the output of `show inventory` commands and parse it, using the `parse` method.
    ```python
    out1 = core.parse('show inventory')
    out2 = nx.parse('show inventory')
    ```
1.  Now we can observe the structure of parsed outputs. We are starting with the parsed output for `DC1-CORE9k-001`. Review it and pay special attention to the highlighted sections.

    **NOTE:** The Python library `pprint` will be imported In this module. This is used to break the output (Python dictionary) onto multiple lines, which is easier to check, instead of having it all on one line.
    ```python
    from pprint import pprint
    ```

1.  Obtain the parsed output for `DC1-CORE9k-001`.
    ```python
    pprint(out1)
    ```
    ```python
    {'slot': {'1': {'rp': {'C9KV-UADP-8P': {'descr': 'Catalyst 9000 UADP 8 Port '
                                                    'Virtual Switch',
                                            'name': 'Switch 1',
                                            'pid': 'C9KV-UADP-8P',
                                            'sn': 'CMLUADP',
                                            'vid': 'V01'}}}}}
    ```
1.  Get the serial number of `DC1-CORE9k-001`:
    ```python
    out1['slot']['1']['rp']['C9KV-UADP-8P']['sn']
    ```
    Your actual serial number may be different.
    ```python
    'CMLUADP'
    ```

1.  Obtain the parsed output for `DC1-NX9k001`.
    ```python
    pprint(out2)
    ```
    ```python
    {'name': {'Chassis': {'description': 'Nexus9000 C9300v Chassis',
                          'pid': 'N9K-C9300v',
                          'serial_number': '9EQIODGKJAM',
                          'slot': 'None'},
              'Slot 1': {'description': 'Nexus 9000v 64 port Ethernet Module',
                        'pid': 'N9K-X9364v',
                        'serial_number': '9WNESY4YI5R',
                        'slot': '1'},
              'Slot 27': {'description': 'Nexus 9000v 64 port Ethernet Module',
                          'pid': 'N9K-vSUP',
                          'serial_number': '9URNEXHLYVG',
                          'slot': '27'}}}
    ```
1.  Get the serial number of `DC1-NX9k001`:
    ```python
    out2['name']['Chassis']['serial_number']
    ```
    Your actual serial number may be different.
    ```python
    '9EQIODGKJAM'
    ```
    Now we have all the needed information to write the next test script.

1.  Exit the pyATS shell.

    ```python
    exit()
    ```

1.  Review the content of the file `lab9b_script.py`, note that we use the data structure learned from pyATS shell in the previous step, to extract a serial number from the output of `show inventory`:
    ```shell
    cat lab9b_script.py
    ```
    ```python
    @aetest.test
    def inventory(self, device):

        if device.os == 'iosxe':

            out = device.parse('show inventory')
            chassis_sn = out['slot']['1']['rp']['C9KV-UADP-8P']['sn']

        ...

        elif device.os == 'nxos':
            out = device.parse('show inventory')
            chassis_sn = out['name']['Chassis']['serial_number']
    ```
    **NOTE:** The path to fetch the serial number from the structures has been explored in the previous step with pyATS shell:

1.  Execute the test script and check the `Detailed Results` section.
    ```shell
    python lab9b_script.py --testbed ~/pyats-lab/testbed.yaml
    ```
    What are the results of these testcases? All fails? Do you have a clue as to why? Continue for the correct answer.

    ```shell
    2026-08-31T23:41:31: %AETEST-INFO: +------------------------------------------------------------------------------+
    2026-08-31T23:41:31: %AETEST-INFO: |                               Detailed Results                               |
    2026-08-31T23:41:31: %AETEST-INFO: +------------------------------------------------------------------------------+
    2026-08-31T23:41:31: %AETEST-INFO:  SECTIONS/TESTCASES                                                      RESULT   
    2026-08-31T23:41:31: %AETEST-INFO: --------------------------------------------------------------------------------
    2026-08-31T23:41:31: %AETEST-INFO: .
    2026-08-31T23:41:31: %AETEST-INFO: |-- common_setup                                                          PASSED
    2026-08-31T23:41:31: %AETEST-INFO: |   `-- establish_connections                                             PASSED
    2026-08-31T23:41:31: %AETEST-INFO: `-- Inventory                                                             FAILED
    2026-08-31T23:41:31: %AETEST-INFO:     |-- setup                                                             PASSED
    2026-08-31T23:41:31: %AETEST-INFO:     |-- inventory[device=Device_DC1-CORE9k-001,_type_switch]              FAILED
    2026-08-31T23:41:31: %AETEST-INFO:     `-- inventory[device=Device_DC1-NX9k001,_type_switch]                 FAILED
    ```

    All the tests have failed, since we have serial numbers from a different network in our contract SNs list at the beginning of `lab9b_script.py` file.

1.  The correct serial numbers can be found in the Failed logs
    ```shell
    2026-08-13T23:18:19: %AETEST-ERROR: Failed reason: CMLUADP is not covered by contract
    ...
    2026-08-13T23:18:19: %AETEST-ERROR: Failed reason: 9EQIODGKJAM is not covered by contract
    ```

1.  Open the file `lab9b_script.py` in Nano editor.
    ```shell
    nano lab9b_script.py
    ```

1.  Replace the serial numbers in the list `contract_sn` with SNs from our testbed's equipment.
    ```python
    # Find and correct this line in the script
    contract_sn = ['CMLUADP', '9EQIODGKJAM']
    ```
1.  When you finish, save changes to file `lab9b_script.py`.

    In nano, press `Ctrl + O`, then `Enter` to save, and `Ctrl + X` to exit.

1.  Еxecute the changed test script once again:
    ```shell
    python lab9b_script.py --testbed ~/pyats-lab/testbed.yaml
    ```
    Now all the testcases should succeed:

    ```shell
    2026-08-31T23:44:09: %AETEST-INFO: +------------------------------------------------------------------------------+
    2026-08-31T23:44:09: %AETEST-INFO: |                               Detailed Results                               |
    2026-08-31T23:44:09: %AETEST-INFO: +------------------------------------------------------------------------------+
    2026-08-31T23:44:09: %AETEST-INFO:  SECTIONS/TESTCASES                                                      RESULT   
    2026-08-31T23:44:09: %AETEST-INFO: --------------------------------------------------------------------------------
    2026-08-31T23:44:09: %AETEST-INFO: .
    2026-08-31T23:44:09: %AETEST-INFO: |-- common_setup                                                          PASSED
    2026-08-31T23:44:09: %AETEST-INFO: |   `-- establish_connections                                             PASSED
    2026-08-31T23:44:09: %AETEST-INFO: `-- Inventory                                                             PASSED
    2026-08-31T23:44:09: %AETEST-INFO:     |-- setup                                                             PASSED
    2026-08-31T23:44:09: %AETEST-INFO:     |-- inventory[device=Device_DC1-CORE9k-001,_type_switch]              PASSED
    2026-08-31T23:44:09: %AETEST-INFO:     `-- inventory[device=Device_DC1-NX9k001,_type_switch]                 PASSED
    ```


</details>

<details>
<summary>Lab 9c. Verifying Routing Information with Parsers and pyATS Learn</summary>


**Objectives:** Check that critical loopback routes are installed in the routing information base (RIB) of each device in the testbed.

The high-level logic of this testcase is as follows:

- Connect to each device in the testbed.
- Learn the routing information from each device RIB.
- Verify that all required critical routes are present in the device RIB.

### Steps

1.  Goto the lab folder, activate the `pyats` virtual environment and read the environment variables:
    ```shell
    cd ~/pyats-lab
    source pyats/bin/activate
    export $(cat ~/pyats-lab/.env | xargs)

    cd ~/pyats-lab/lab9c
    ```

1.  Let's connect to the pyATS shell and check our idea.
    ```shell
    pyats shell --testbed-file ~/pyats-lab/testbed.yaml
    ```

1.  Input the following code into pyATS shell:
    ```python
    p1 = testbed.devices['P1']
    p1.connect()
    ```
    pyATS uses the `learn` method to collect the set of show commands output for a feature configured on the device, to get its snapshot and store it into a structured format (Python dictionary).
    ```python
    p1_routes = p1.learn('routing')
    ```
    Now we can observe the structure of the parsed outputs. We are starting with the parsed output for `P1`.

1.  Import `pprint` library in pyATS shell:
    ```python
    from pprint import pprint
    ```

1.  Observe the `P1` routes output in pyATS shell:
    ```python
    pprint(p1_routes.info)
    ```
    ```python
    {'vrf': {'default': {'address_family': {'ipv4': {'routes': {'0.0.0.0/0': {'active': True,
                                                                              'metric': 0,
                                                                              'next_hop': {'next_hop_list': {1: {'index': 1,
                                                                                                                'next_hop': '10.10.202.1',
                                                                                                                'updated': '5d23h'}}},
                                                                              'route': '0.0.0.0/0',
                                                                              'route_preference': 1,
                                                                              'source_protocol': 'static',
                                                                              'source_protocol_codes': 'S*'},
                                                                '1.0.100.1/32': {'active': True,
                                                                                'next_hop': {'outgoing_interface': {'Loopback0': {'outgoing_interface': 'Loopback0'}}},
                                                                                'route': '1.0.100.1/32',
                                                                                'source_protocol': 'local',
                                                                                'source_protocol_codes': 'L'},
                                                                '1.0.100.2/32': {'active': True,
                                                                                'metric': 2,
                                                                                'next_hop': {'next_hop_list': {1: {'index': 1,
                                                                                                                    'next_hop': '1.100.7.2',
                                                                                                                    'outgoing_interface': 'GigabitEthernet0/0/0/0',
                                                                                                                    'updated': '23:22:16'}}},
                                                                                'route': '1.0.100.2/32',
                                                                                'route_preference': 110,
                                                                                'source_protocol': 'ospf',
                                                                                'source_protocol_codes': 'O'},
    ...
    ```
    Now we understand that RIB routes for `P1` are stored under the following path:
    ```python
    pprint(p1_routes.info['vrf']['default']['address_family']['ipv4']['routes'])
    ```

1.  Exit the pyATS shell.

    ```python
    exit()
    ```

1.  Examine the file `lab9c_script.py`.
    ```shell
    cat lab9c_script.py
    ```

1.  Review the content of `routes` testcase, note that we use the path to routes in RIB from the previous step to get the routing information. First we'll get a snapshot of the `routing` feature.
    ```shell
        @aetest.test
        def routes(self, device):
            """
            Verify that all device have golden_routes installed in RIB
            """

            output = device.learn('routing')
            rib = output.info['vrf']['default']['address_family']['ipv4']['routes']
    ```

1.  Then we compare the loopback routes stored in `golden_routes list`, with the content of `rib`.
    ```python
    golden_routes = ['1.0.100.1/32', '1.0.100.2/32', '1.0.100.3/32']
    ```

    If the loopback route is not found, then we force the test case to fail.
    ```shell
    for route in golden_routes:
      if route not in rib:
          self.failed(f'{route} is not found')
      else:
          pass
    ```

    Golden routes are /32 networks of loopback interfaces on `P1`, `P2`, and `P3`.

    Loopback0 on `P1`:
    ```shell
    RP/0/RP0/CPU0:P1#show ip interface brief
    Interface                      IP-Address      Status          Protocol Vrf-Name
    Loopback0                      1.0.100.1       Up              Up       default
    ```
    Loopback0 on `P2`:
    ```shell
    RP/0/RP0/CPU0:P2#show ip interface brief
    Interface                      IP-Address      Status          Protocol Vrf-Name
    Loopback0                      1.0.100.2       Up              Up       default
    ```
    Loopback0 on `P3`:
    ```shell
    RP/0/RP0/CPU0:P3#show ip interface brief
    Interface                      IP-Address      Status          Protocol Vrf-Name
    Loopback0                      1.0.100.3       Up              Up       default
    ```

1. Execute the test script and check the results section:
    ```shell
    python lab9c_script.py --testbed ~/pyats-lab/testbed.yaml
    ```
    ```shell
    2026-09-01T19:05:25: %AETEST-INFO: +------------------------------------------------------------------------------+
    2026-09-01T19:05:25: %AETEST-INFO: |                               Detailed Results                               |
    2026-09-01T19:05:25: %AETEST-INFO: +------------------------------------------------------------------------------+
    2026-09-01T19:05:25: %AETEST-INFO:  SECTIONS/TESTCASES                                                      RESULT   
    2026-09-01T19:05:25: %AETEST-INFO: --------------------------------------------------------------------------------
    2026-09-01T19:05:25: %AETEST-INFO: .
    2026-09-01T19:05:25: %AETEST-INFO: |-- common_setup                                                          PASSED
    2026-09-01T19:05:25: %AETEST-INFO: |   `-- establish_connections                                             PASSED
    2026-09-01T19:05:25: %AETEST-INFO: `-- Routing                                                               PASSED
    2026-09-01T19:05:25: %AETEST-INFO:     |-- setup                                                             PASSED
    2026-09-01T19:05:25: %AETEST-INFO:     |-- routes[device=Device_P1,_type_router]                             PASSED
    2026-09-01T19:05:25: %AETEST-INFO:     |-- routes[device=Device_P2,_type_router]                             PASSED
    2026-09-01T19:05:25: %AETEST-INFO:     `-- routes[device=Device_P3,_type_router]                             PASSED
    2026-09-01T19:05:25: %AETEST-INFO: +------------------------------------------------------------------------------+
    2026-09-01T19:05:25: %AETEST-INFO: |                                   Summary                                    |
    2026-09-01T19:05:25: %AETEST-INFO: +------------------------------------------------------------------------------+
    2026-09-01T19:05:25: %AETEST-INFO:  Number of ABORTED                                                            0 
    2026-09-01T19:05:25: %AETEST-INFO:  Number of BLOCKED                                                            0 
    2026-09-01T19:05:25: %AETEST-INFO:  Number of ERRORED                                                            0 
    2026-09-01T19:05:25: %AETEST-INFO:  Number of FAILED                                                             0 
    2026-09-01T19:05:25: %AETEST-INFO:  Number of PASSED                                                             2 
    2026-09-01T19:05:25: %AETEST-INFO:  Number of PASSX                                                              0 
    2026-09-01T19:05:25: %AETEST-INFO:  Number of SKIPPED                                                            0 
    2026-09-01T19:05:25: %AETEST-INFO:  Total Number                                                                 2 
    2026-09-01T19:05:25: %AETEST-INFO:  Success Rate                                                            100.0% 
    2026-09-01T19:05:25: %AETEST-INFO: --------------------------------------------------------------------------------
    ```


</details>

<details>
<summary>Lab 9d. Running Ping to Verify Reachability</summary>


**Objectives:** Test reachability between `P1` and `P2` by using the ping command.

The high-level logic of this testcase is as follows:

- Connect to each device in the testbed.
- Identify the links between `P1` and `P2`.
- Collect the IP addresses from both ends of these links.
- Run ping tests from `P1` to the discovered destination IP addresses.

For this lab pyATS requires the knowledge of network topology in the testbed YAML file. The Testbed YAML file for this lab is named `testbed-withTopology.yaml` and has been pre-created.  
The `testbed-withTopology.yaml` is identical to `testbed.yaml` except with the addition of the `topology` section.

### Steps
1.  Goto the lab folder, activate the `pyats` virtual environment and read the environment variables:
    ```shell
    cd ~/pyats-lab
    source pyats/bin/activate
    export $(cat ~/pyats-lab/.env | xargs)

    cd ~/pyats-lab/lab9d
    ```

1.  Examine the `topology` section of `testbed-withTopology.yaml` file.
    ```shell
    cat ~/pyats-lab/testbed-withTopology.yaml
    ```

    ```yaml
    ...
    topology:
      P1:
        interfaces:
          MgmtEth0/RP0/CPU0/0:
            ipv4: 10.10.202.42/24
            link: mgmt
            type: ethernet
          GigabitEthernet0/0/0/0:
            ipv4: 1.100.7.1/24
            link: P1-to-P2
            type: ethernet
      P2:
        interfaces:
          MgmtEth0/RP0/CPU0/0:
            ipv4: 10.10.202.43/24
            link: mgmt
            type: ethernet
          GigabitEthernet0/0/0/0:
            ipv4: 1.100.7.2/24
            link: P1-to-P2
            type: ethernet
          GigabitEthernet0/0/0/5:
            ipv4: 1.100.32.2/24
            link: P2-to-P3
            type: ethernet
      P3:
        interfaces:
          MgmtEth0/RP0/CPU0/0:
            ipv4: 10.10.202.44/24
            link: mgmt
            type: ethernet
          GigabitEthernet0/0/0/4:
            ipv4: 1.100.32.3/24
            link: P2-to-P3
            type: ethernet
    ```

1.  Validate testbed file.
    ```shell
    pyats validate testbed ~/pyats-lab/testbed-withTopology.yaml
    ```
    ```shell
    Loading testbed file: /home/student/pyats-lab/testbed-withTopology.yaml
    --------------------------------------------------------------------------------

    Testbed Name:
        pyATS Lab

    Testbed Devices:
    .
    |-- DC1-CORE9k-001 [iosxe/cat9k]
    |-- DC1-NX9k001 [nxos/n9k]
    |-- P1 [iosxr/xrv9k]
    |   |-- GigabitEthernet0/0/0/0 ----------> P1-to-P2
    |   `-- MgmtEth0/RP0/CPU0/0 ----------> mgmt
    |-- P2 [iosxr/xrv9k]
    |   |-- GigabitEthernet0/0/0/0 ----------> P1-to-P2
    |   |-- GigabitEthernet0/0/0/5 ----------> P2-to-P3
    |   `-- MgmtEth0/RP0/CPU0/0 ----------> mgmt
    `-- P3 [iosxr/xrv9k]
        |-- GigabitEthernet0/0/0/4 ----------> P2-to-P3
        `-- MgmtEth0/RP0/CPU0/0 ----------> mgmt

    YAML Lint Messages
    ------------------

    Warning Messages
    ----------------
    - Device 'DC1-CORE9k-001' has no interface definitions
    - Device 'DC1-NX9k001' has no interface definitions
    ```

1.  Let's connect to pyATS shell and check our idea:
    ```shell
    pyats shell --testbed-file ~/pyats-lab/testbed-withTopology.yaml
    ```
1.  Input the following code into pyATS shell:
    ```python
    p1 = testbed.devices['P1']
    p2 = testbed.devices['P2']
    ```
1.  pyATS has a `find_links(device_name)` method to find all the links between two devices in the topology. Let's find the links between `P1` and `P2`.
    ```python
    p1.find_links(p2)
    ```
1.  Observe the output:
    ```shell
    {<Link object 'mgmt' at 0x72f1ae719820>, <Link object 'P1-to-P2' at 0x72f1ad76c380>}
    ```

    Before studying the code and running the next script, let's dive into the details on how information about a topology is stored in a testbed object (see the illustration that follows for a graphical representation of the explanation).

    Things to know about the structure of the testbed object (created from the testbed YAML file specified: `testbed-withTopology.yaml`):

    - The pyATS `Testbed` object contains the Python dictionary `devices`.
    - Elements of the `devices` dictionary are the `Device` objects.
    - Each object in the `devices` dictionary stores dictionary `interfaces` (contains `interface` objects).
    - Each **interface** object stores the `link` object.

    ![](./Lab_Guide-images/media/image34.png)

    - The `Testbed` object is the top container object, containing all the testbed devices and all the subsequent information that is generic to the testbed.
    - `Device` objects represent physical and/or virtual hardware in a testbed topology.
    - `Interface` objects represent a physical/virtual interface that connects to a link of some sort (for example, Ethernet, ATM, Loopback, and so on).
    - `Link` objects represent the connection (wire) between two or more interfaces within a testbed topology.

    ![](./Lab_Guide-images/media/image35.png)

    Let's check the structure depicted above using our topology. We will find all the links connected between `P1` and `P2`.

    **IMPORTANT**: We can get the value of an attribute for each object. For example, we can get a link to which an interface object belongs by calling a `link` attribute. We can also reference interfaces which belong to this link, by calling the `interfaces` attribute (see code below).

1.  Paste the following snippet to pyATS shell:

    1.  Copy and paste the code into the pyATS shell:
        ```python
        p1 = testbed.devices['P1']
        p2 = testbed.devices['P2']
        links = p1.find_links(p2)

        for link in links:
            print(f'\n# {link}')
            for link_iface in link.interfaces:
                print(f'## {link_iface}')
                print(f'### link_iface.ipv4 = {link_iface.ipv4}, {type(link_iface.ipv4)}')
                print(f'### link_iface.ipv4.ip = {link_iface.ipv4.ip}, {type(link_iface.ipv4.ip)}')
        ```
    1.  Hit the `Enter` key again to execute the code block.

        `Enter`

    1.  Refer to the command output:

        - **#Link P1-to-P2** - represents interfaces of all devices connected to the link between `P1` and `P2`.
        - **#Link mgmt** -- represents interfaces of all devices (`P1`, `P2`) connected to a management network.

        ```shell
        # Link mgmt
        ## Interface MgmtEth0/RP0/CPU0/0, type ethernet
        ### link_iface.ipv4 = 10.10.202.42/24, <class 'ipaddress.IPv4Interface'>
        ### link_iface.ipv4.ip = 10.10.202.42, <class 'ipaddress.IPv4Address'>
        ## Interface MgmtEth0/RP0/CPU0/0, type ethernet
        ### link_iface.ipv4 = 10.10.202.43/24, <class 'ipaddress.IPv4Interface'>
        ### link_iface.ipv4.ip = 10.10.202.43, <class 'ipaddress.IPv4Address'>
        ## Interface MgmtEth0/RP0/CPU0/0, type ethernet
        ### link_iface.ipv4 = 10.10.202.44/24, <class 'ipaddress.IPv4Interface'>
        ### link_iface.ipv4.ip = 10.10.202.44, <class 'ipaddress.IPv4Address'>

        # Link P1-to-P2
        ## Interface GigabitEthernet0/0/0/0, type ethernet
        ### link_iface.ipv4 = 1.100.7.1/24, <class 'ipaddress.IPv4Interface'>
        ### link_iface.ipv4.ip = 1.100.7.1, <class 'ipaddress.IPv4Address'>
        ## Interface GigabitEthernet0/0/0/0, type ethernet
        ### link_iface.ipv4 = 1.100.7.2/24, <class 'ipaddress.IPv4Interface'>
        ### link_iface.ipv4.ip = 1.100.7.2, <class 'ipaddress.IPv4Address'>
        ```
1.  Exit the pyATS shell.

    ```python
    exit()
    ```

1.  Examine the file `lab9d_script.py`:
    ```shell
    cat lab9d_script.py
    ```
1.  Review the content of the `PingTestcase` test case, look at the `def setup(self)` function. Code in this function follows the logic used in the previous step:

    - Get all the links between `P1` and `P2` `p1.find_links(p2)`.
    - Get interfaces for each link `for iface in links.interfaces` and append its IPv4 address `iface.ipv4.ip` into list `dest_ips`, to use them further in `ping` commands.

    To exclude management IP addressing space, there is a check whether an IP address on a link is from a management address space (if dest_ip not in mgmt_net). If an IP address is from a management IP address, it's not appended to the list dest_ips.

    **NOTE:** Note that the IP address in the `link_iface.ipv4.ip` object is of the IPv4Address type so we can check whether it overlaps with IPv4Network without any conversion of type (hence `if dest_ip not in mgmt_net` is used).

    The management network is defined at the top.
    ```python
    # Management network IP range
    mgmt_net = IPv4Network('10.10.202.0/24')
    ```

    The code of the `setup(self)` function is shown below:
    ```python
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
    ```

    A `ping` command for each IPv4 address of both ends of the links between `P1` and `P2` is executed in the function `def ping(self, dest_ip)`.

    **NOTE:** Note the following:

    1. In this module we are not passing `Device` objects into `@aetest.test` from `@aetest.setup` using `aetest.loop.mark` as it has been done in previous tasks:

        `aetest.loop.mark(self.error_logs, device=devices)`

    1. In this module we are passing `dest_ip` one-by-one from the `dest_ips` list:

        `aetest.loop.mark(self.ping, dest_ip=dest_ips)`

    1. To get a Device object we call the `self.parent.parameters` attribute:
        ```python
        p1 = self.parent.parameters['testbed'].devices['P1']
        ```
    The string returned by a ping operation is shown below. The field that must be extracted is underlined:
    ```shell
    Success rate is 100 percent (5/5), round-trip min/avg/max = 4/4/6 ms
    ----------------   --------
    ```
    To check this field, we use a regular expression, it extracts packet success rate from the ping command's output. If the success rate is great than or equal to 80% (to accommodate the potential first ping drop due to ARP resolution) then the test case should pass successfully:
    ```python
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
    ```

1.  Execute the created test script and check the `results` section; all pings should succeed:
    ```shell
    python lab9d_script.py --testbed ~/pyats-lab/testbed-withTopology.yaml
    ```
    ```shell
    2026-09-01T20:57:57: %AETEST-INFO: +------------------------------------------------------------------------------+
    2026-09-01T20:57:57: %AETEST-INFO: |                               Detailed Results                               |
    2026-09-01T20:57:57: %AETEST-INFO: +------------------------------------------------------------------------------+
    2026-09-01T20:57:57: %AETEST-INFO:  SECTIONS/TESTCASES                                                      RESULT   
    2026-09-01T20:57:57: %AETEST-INFO: --------------------------------------------------------------------------------
    2026-09-01T20:57:57: %AETEST-INFO: .
    2026-09-01T20:57:57: %AETEST-INFO: |-- common_setup                                                          PASSED
    2026-09-01T20:57:57: %AETEST-INFO: |   `-- establish_connections                                             PASSED
    2026-09-01T20:57:57: %AETEST-INFO: `-- PingTestcase                                                          PASSED
    2026-09-01T20:57:57: %AETEST-INFO:     |-- setup                                                             PASSED
    2026-09-01T20:57:57: %AETEST-INFO:     |-- ping[dest_ip=1.100.7.1]                                           PASSED
    2026-09-01T20:57:57: %AETEST-INFO:     `-- ping[dest_ip=1.100.7.2]                                           PASSED
    2026-09-01T20:57:57: %AETEST-INFO: +------------------------------------------------------------------------------+
    2026-09-01T20:57:57: %AETEST-INFO: |                                   Summary                                    |
    2026-09-01T20:57:57: %AETEST-INFO: +------------------------------------------------------------------------------+
    2026-09-01T20:57:57: %AETEST-INFO:  Number of ABORTED                                                            0 
    2026-09-01T20:57:57: %AETEST-INFO:  Number of BLOCKED                                                            0 
    2026-09-01T20:57:57: %AETEST-INFO:  Number of ERRORED                                                            0 
    2026-09-01T20:57:57: %AETEST-INFO:  Number of FAILED                                                             0 
    2026-09-01T20:57:57: %AETEST-INFO:  Number of PASSED                                                             2 
    2026-09-01T20:57:57: %AETEST-INFO:  Number of PASSX                                                              0 
    2026-09-01T20:57:57: %AETEST-INFO:  Number of SKIPPED                                                            0 
    2026-09-01T20:57:57: %AETEST-INFO:  Total Number                                                                 2 
    2026-09-01T20:57:57: %AETEST-INFO:  Success Rate                                                            100.0% 
    2026-09-01T20:57:57: %AETEST-INFO: --------------------------------------------------------------------------------
    ```

As a bonus, use the NetBox-generated testbed instead of defining the topology manually. In practice, network topology is often maintained in an inventory system such as NetBox, which can serve as the source of truth for current interface and IP address data.

1.  Validate testbed file generated by NetBox.
    ```shell
    pyats validate testbed ~/pyats-lab/lab3/testbed-netbox.yaml
    ```
    ```shell
    Loading testbed file: /home/student/pyats-lab/lab3/testbed-netbox.yaml
    --------------------------------------------------------------------------------

    Testbed Name:
        testbed-netbox

    Testbed Devices:
    .
    |-- DC1-CORE9k-001 [iosxe/iosxe]
    |   `-- GigabitEthernet0/0
    |-- DC1-NX9k001 [nxos/nxos]
    |   `-- mgmt0
    |-- P1 [iosxr/iosxr]
    |   |-- GigabitEthernet0/0/0/0 ----------> cable_num_1
    |   `-- MgmtEth0/RP0/CPU0/0
    |-- P2 [iosxr/iosxr]
    |   |-- GigabitEthernet0/0/0/0 ----------> cable_num_1
    |   |-- GigabitEthernet0/0/0/5 ----------> cable_num_2
    |   `-- MgmtEth0/RP0/CPU0/0
    `-- P3 [iosxr/iosxr]
        |-- GigabitEthernet0/0/0/4 ----------> cable_num_2
        `-- MgmtEth0/RP0/CPU0/0

    YAML Lint Messages
    ------------------
    ```

1.  Run the Ping test with the NetBox generated testbed from previous lab.
    ```shell
    python lab9d_script.py --testbed ~/pyats-lab/lab3/testbed-netbox.yaml
    ```

1.  It should yield the same results.
    ```shell
    2026-10-08T22:29:24: %AETEST-INFO: +------------------------------------------------------------------------------+
    2026-10-08T22:29:24: %AETEST-INFO: |                               Detailed Results                               |
    2026-10-08T22:29:24: %AETEST-INFO: +------------------------------------------------------------------------------+
    2026-10-08T22:29:24: %AETEST-INFO:  SECTIONS/TESTCASES                                                      RESULT   
    2026-10-08T22:29:24: %AETEST-INFO: --------------------------------------------------------------------------------
    2026-10-08T22:29:24: %AETEST-INFO: .
    2026-10-08T22:29:24: %AETEST-INFO: |-- common_setup                                                          PASSED
    2026-10-08T22:29:24: %AETEST-INFO: |   `-- establish_connections                                             PASSED
    2026-10-08T22:29:24: %AETEST-INFO: `-- PingTestcase                                                          PASSED
    2026-10-08T22:29:24: %AETEST-INFO:     |-- setup                                                             PASSED
    2026-10-08T22:29:24: %AETEST-INFO:     |-- ping[dest_ip=1.100.7.1]                                           PASSED
    2026-10-08T22:29:24: %AETEST-INFO:     `-- ping[dest_ip=1.100.7.2]                                           PASSED
    2026-10-08T22:29:24: %AETEST-INFO: +------------------------------------------------------------------------------+
    2026-10-08T22:29:24: %AETEST-INFO: |                                   Summary                                    |
    2026-10-08T22:29:24: %AETEST-INFO: +------------------------------------------------------------------------------+
    2026-10-08T22:29:24: %AETEST-INFO:  Number of ABORTED                                                            0 
    2026-10-08T22:29:24: %AETEST-INFO:  Number of BLOCKED                                                            0 
    2026-10-08T22:29:24: %AETEST-INFO:  Number of ERRORED                                                            0 
    2026-10-08T22:29:24: %AETEST-INFO:  Number of FAILED                                                             0 
    2026-10-08T22:29:24: %AETEST-INFO:  Number of PASSED                                                             2 
    2026-10-08T22:29:24: %AETEST-INFO:  Number of PASSX                                                              0 
    2026-10-08T22:29:24: %AETEST-INFO:  Number of SKIPPED                                                            0 
    2026-10-08T22:29:24: %AETEST-INFO:  Total Number                                                                 2 
    2026-10-08T22:29:24: %AETEST-INFO:  Success Rate                                                            100.0% 
    2026-10-08T22:29:24: %AETEST-INFO: --------------------------------------------------------------------------------
    ```

**Module Conclusion:**
In this module, you built pyATS testcases to check device logs, verify inventory serial numbers and required routes, and test link reachability using topology data from a testbed.

</details>

</details>

<details>
<summary>Module 10. Viewing Test Results in a Browser</summary>


**Objectives:** Learn how to present pyATS test results in a browser using the `pyats run job` command, which is easier to review than raw terminal output.

When a test is executed with `pyats run job`, the following advantages are provided:

- Test logs are archived for later review.
- Test results are displayed in a graphical browser view.
- Multiple Python test scripts can be executed as part of one job.

To use `pyats run job`, a special file "job file" (written in Python) should be created.

**A job file looks as shown below:**

`<test_name1>` - specifies the path in the system to the Python file with the first list of tests (for example `lab9c_script.py`).

`<test_name2>` - specifies the path to the Python file with the second list of tests (for example `lab9d_script.py`).

The method `run` from the imported library `ats.easypy` instructs the system to run tests in sequence.
```python
import os
from ats.easypy import run
from genie.testbed import load

def main():
    # Find the location of the script in relation to the job file
    <test_name1> = '<file_with_tests1.py>'
    <test_name2> = '<file_with_tests2.py>'
    testbed = load('testbed.yaml')

    # Execute the testscript
    run(testscript=<test_name1>, pyats_testbed = testbed)
    run(testscript=<test_name2>, pyats_testbed = testbed)
```
To call `pyats run job`, use the following command in a Bash shell:
```shell
pyats run job <job-file>
```
Schematically, the process of `pyats run job` can be shown as follows:

![PyATS Run Job Process](./Lab_Guide-images/media/image40.png)

<details>
<summary>Lab 10. Running a pyATS Job</summary>


### Steps

In this lab, you will use `pyats run job` to execute `lab10_runtestsjob.py`, which runs a test script from Lab 9d. You will then review the job results and logs in a browser.

1.  Goto the lab folder, activate the `pyats` virtual environment and read the environment variables:
    ```shell
    cd ~/pyats-lab
    source pyats/bin/activate
    export $(cat ~/pyats-lab/.env | xargs)

    cd ~/pyats-lab/lab10
    ```

1.  Examine `runtestsjob.py` file.
    ```shell
    cat lab10_runtestsjob.py
    ```

1.  Execute the pyATS job file with the `pyats run job` command:
    ```shell
    pyats run job lab10_runtestsjob.py
    ```

1.  After completion of the job, run this command to start the web server service and allow any client IP to access it on the specified port to check the results:
    ```shell
    # This command run at foreground, so don't close Linux shell, otherwise, it will stop the local pyATS web server.

    pyats logs view --host 0.0.0.0 --port 8080
    ```
    ```shell
    # Open a browser from you own computer, goto

    http://10.10.202.2:8080
    ```

1.  In the browser see the last jobs run.

    Click the upper line in a list to open results of the last job run:

    PyATS Log Viewer List of jobs run

    ![](./Lab_Guide-images/media/image41.png)

1.  Detailed results of the tests comprising the last run job would be shown.

    **NOTE:** Pay special attention to the result of each test, which is shown along with start time and run time of each test.

    PyATS Log Viewer Results Page

    ![](./Lab_Guide-images/media/image42.png)

1.  Click on the test `ping[dest_ip]`, a detailed log from the execution of this test will be shown on the right side of the window.

1.  Click on the `PASSED` button for the test `ping[dest_ip]`, ensure test passed message is shown.

    PyATS Log Viewer Ping Test Results

    ![](./Lab_Guide-images/media/image43.png)

1.  Stop running pyATS web server:

    `Ctrl + C`


**What you should learn from this Scenario:**

`pyATS run` is a very handy tool and it's recommended that you use it to run your pyATS tests.

You might also check the official documentation for the details at this site:

<https://pubhub.devnetcloud.com/media/pyats/docs/cli/pyats_run.html#pyats-run-job>

**Module Conclusion:**
In this module, you learned to launch pyATS jobs with `pyats run job` and review archived test results and detailed logs in the browser-based log viewer.

</details>

</details>

<details>
<summary>Module 11. Useful pyATS Libraries</summary>


**Objectives:** Learn some of the most useful utility functions provided by pyATS and Genie for data extraction and parallel execution.

<details>
<summary>Lab 11a. pyATS Dq (Dictionary Query)</summary>


Parsed device data is often nested several levels deep, and its structure can differ between operating systems. Finding a value by manually traversing dictionaries or hardcoding every key in a path can make scripts verbose and fragile. Dq addresses this by providing a concise way to search structured data and extract matching values.

pyATS Dq is a utility in Cisco's Genie library designed to simplify data extraction from deeply nested Python dictionaries or JSON objects. It replaces verbose, error-prone manual loops with a clean, chained query interface.

### Key Capabilities

* **Chained Operations:** Combine multiple filter operations sequentially to drill down into parsed data structure layers.
* **Declarative Syntax:** Eliminate multi-level `for` loops and `try-except` blocks by declaring exactly what keys or values you need.
* **Flexible Extraction:** Retrieve targeted keys, absolute values, or entire filtered sub-dictionaries from any depth automatically.

### Quick Syntax Reference

* `Dq(data)`: Initializes the query engine with your dictionary structure.
* `.contains('key_name')`: Filters the dataset down to paths including the specified key.
* `.get_values('key_name')`: Extracts all values assigned to the target key across the structure.

### Steps

1.  Goto the lab folder, activate the `pyats` virtual environment and read the environment variables:
    ```shell
    cd ~/pyats-lab
    source pyats/bin/activate
    export $(cat ~/pyats-lab/.env | xargs)
    ```

1.  Let's connect to pyATS shell and check our idea:
    ```shell
    pyats shell --testbed-file ~/pyats-lab/testbed.yaml
    ```

1.  Input the following code into pyATS shell:
    ```python
    core = testbed.devices['DC1-CORE9k-001']
    core.connect()
    ```

1.  Get the `show inventory` parsed data and use `pprint` to display the data.
    ```python
    out = core.parse('show inventory')

    from pprint import pprint
    pprint(out)
    ```
    ```python
    {'slot': {'1': {'rp': {'C9KV-UADP-8P': {'descr': 'Catalyst 9000 UADP 8 Port '
                                                    'Virtual Switch',
                                            'name': 'Switch 1',
                                            'pid': 'C9KV-UADP-8P',
                                            'sn': 'CMLUADP',
                                            'vid': 'V01'}}}}}
    ```

1.  If we were to get the value of the key `sn` (serial number), normally we will do this.  
    It is tedious and you need to hardcode or know ahead of time the chain of key names to reach the desired value.
    ```python
    out['slot']['1']['rp']['C9KV-UADP-8P']['sn']
    'CMLUADP'
    ```

1.  But using Dq it can be done easier. Import `Dq` from the `genie.utils` library.  
    Then use the `Dq` `contains` and `get_values` methods to get the `serial_number`.  
    There is no hardcoding the chain of keys or knowing ahead of time what those key names are.
    ```python
    from genie.utils import Dq

    Dq(out).contains('rp').get_values('sn')
    ['CMLUADP']
    ```

1.  Exit the pyATS shell.

    ```python
    exit()
    ```

</details>

<details>
<summary>Lab 11b. pyATS Pcall (Parallel Call)</summary>


Without parallel execution, a script typically processes devices one at a time and waits for each command to finish before moving to the next device. Across a large network, these waits accumulate, making the script slow and difficult to scale.

pyATS Pcall is a multiprocessing utility within the pyATS framework that runs multiple Python tasks or function calls simultaneously across different devices or targets. It simplifies parallel execution by managing process creation, result collection, and tracking behind a clean interface.

### Key Capabilities

* **True Concurrency:** Executes repetitive automation tasks (like configuration pushes or state verification) across dozens of network devices at the exact same time.
* **Simplified Multiprocessing:** Eliminates the need to write boilerplate code using Python's native `multiprocess` or `threading` libraries.
* **Aggregated Results:** Automatically collects, organizes, and returns the execution outputs from all parallel workers back to the main script.

### Steps

1.  Goto the lab folder, activate the `pyats` virtual environment and read the environment variables:
    ```shell
    cd ~/pyats-lab
    source pyats/bin/activate
    export $(cat ~/pyats-lab/.env | xargs)

    cd ~/pyats-lab/lab11b
    ```

1.  Examine file `lab11b_script.py`. 

    ```shell
    cat lab11b_script.py
    ```

    The `run_command` function connects to a device, runs `show clock`, prints the output, and then waits five seconds. This delay makes the execution mode easy to observe: timestamps close together indicate that commands ran in parallel, while sequential execution would produce timestamps several seconds apart.
    ```python
    def run_command(device, cmd):
        print("CMD",device,cmd)
        device.connect(log_stdout=False)
        command_output = device.execute(cmd)
        print(command_output)
        time.sleep(5)
    ```

    See the code on how to run through all devices in parallel using `pcall` through, compare to the code that run sequentially using `for device in devices:` loop.
    ```python
    from pyats.async_ import pcall

    # 4a. Run through all devices in parallel
    print('\n\n--- Run through all devices in parallel ---')
    arguments = {'cmd': ['show clock'] * len(devices) }
    pcall(run_command, device=devices, **arguments)

    # 4b. Run throught each device sequentially
    print('\n\n--- Run throught each device sequentially ---')
    arguments = {'cmd': ['show clock']}
    for device in devices:
        run_command(device, **arguments)
    ```

1.  Run the script and compare the output speed of the two batches. Because `pcall` runs the device tasks concurrently, the first batch should finish faster than the sequential loop in the second batch.
    ```shell
    python lab11b_script.py --testbed ~/pyats-lab/testbed.yaml
    ```

**Module Conclusion:**
In this module, you learned to query nested parsed data with Genie Dq and use pyATS `pcall` to run tasks across devices in parallel.

</details>

</details>

<details>
<summary>Module 12. Configuring Network Devices with pyATS</summary>

**Objectives:** Demonstrate how to automate interface configuration changes on Cisco IOS-XE devices using the **pyATS framework**. You will learn how to establish a CLI connection to a target device, verify its operating system, and push configuration commands to update an interface description. The script also includes basic structured error handling to capture and report configuration failures.

### Key Learning Objectives
* **Device Connectivity**: Initialize non-interactive CLI sessions using pyATS abstractions.
* **OS Verification**: Apply conditional logic based on the device operating system.
* **Configuration Deployment**: Push multi-line configuration blocks directly to active interfaces.
* **Error Handling**: Capture and diagnose command failures using `SubCommandFailure`.

<details>
<summary>Lab 12. Configuring Devices with pyATS</summary>


### Steps

1.  Goto the lab folder, activate the `pyats` virtual environment and read the environment variables:
    ```shell
    cd ~/pyats-lab
    source pyats/bin/activate
    export $(cat ~/pyats-lab/.env | xargs)

    cd ~/pyats-lab/lab12
    ```

1.  Examine the file `lab12_script.py`.
    ```shell
    cat lab12_script.py 
    ```

    The script loads the specified testbed and configures the `Loopback0` interface description as `configured via pyATS Automation` on each IOS XR device. It uses `pcall` to apply the change to the devices concurrently.

    ```python
    import argparse
    from genie.testbed import load
    from pyats.async_ import pcall
    from unicon.core.errors import SubCommandFailure

    # 1. Parse the command line --testbed flag
    parser = argparse.ArgumentParser()
    parser.add_argument('--testbed', dest='testbed_file', required=True, help='Path to testbed YAML')
    args = parser.parse_args()

    # 2. Dynamically load the testbed file from the flag input
    testbed = load(args.testbed_file)

    # 3. Define the configuration commands
    config_commands = """
    interface Loopback0
    description configured via pyATS Automation
    """

    def config_device(device):
        # Push the configuration

        if device.os == 'iosxr':
            # Connect to the device
            device.connect(init=['cli'], log_stdout=False)

            try:
                device.configure(config_commands)
                print(f"Description applied successfully on {device.name}.")
            except SubCommandFailure as e:
                print(f"Configuration failed on {device.name}: {e}")

    # 4. Call devices concurrently using pcall
    devices = list(testbed.devices.values())
    pcall(config_device, device=devices)
    ```

1.  Run the script and observe.
    ```shell
    python lab12_script.py --testbed ~/pyats-lab/testbed.yaml
    ```
    The order of the device names may vary because `pcall` runs the device tasks concurrently.
    ```shell
    Description applied successfully on P2.
    Description applied successfully on P3.
    Description applied successfully on P1.
    ```

1.  Verify the interface description changes made to the devices.
    1.  Connect to P1 (P2, P3):
        ```
        ssh cisco@10.10.202.42
        ```
        ```
        RP/0/RP0/CPU0:P1#show run interface lo0
        Fri Oct  9 18:41:58.500 UTC
        interface Loopback0
          description configured via pyATS Automation
          ipv4 address 1.0.100.1 255.255.255.255
        !
        ```
        ```
        exit
        ```

Next, introduce a syntax error in the configuration and observe how the script handles it.

1.  Intentionally misspell `interface` as `terface`.
    ```shell
    nano lab12_script.py
    ```
    ```python
    # 3. Define the configuration commands
    config_commands = """
    terface Loopback0
      description configured via pyATS Automation
    """
    ```

1.  Save and exit nano editor.

    In nano, press `Ctrl + O`, then `Enter` to save, and `Ctrl + X` to exit.

1.  Run the script and observe the failure outputs.
    ```shell
    python lab12_script.py --testbed ~/pyats-lab/testbed.yaml
    ```

    The misspelled `terface` command causes IOS XR to return an invalid-input error. `device.configure()` raises a `SubCommandFailure`, which the script catches and reports for each device instead of terminating with an unhandled exception.

    ```shell
    Configuration failed on P1: ('sub_command failure, patterns matched in the output:', ['^%\\s*[Ii]nvalid (command|input|number)'], 'service result', "\r\n\rRP/0/RP0/CPU0:terface Loopback0\r\n\r                           ^\r\n% Invalid input detected at '^' marker.\r\nRP/0/RP0/CPU0: description configured via pyATS Automation\r\n\r                                ^\r\n% Invalid input detected at '^' marker.\r\nRP/0/RP0/CPU0:commit\r\n\rFri Oct  9 19:00:17.504 UTC\r\nNo configuration changes to commit.\r\nRP/0/RP0/CPU0:")
    Configuration failed on P3: ('sub_command failure, patterns matched in the output:', ['^%\\s*[Ii]nvalid (command|input|number)'], 'service result', "\r\n\rRP/0/RP0/CPU0:terface Loopback0\r\n\r                           ^\r\n% Invalid input detected at '^' marker.\r\nRP/0/RP0/CPU0: description configured via pyATS Automation\r\n\r                                ^\r\n% Invalid input detected at '^' marker.\r\nRP/0/RP0/CPU0:commit\r\n\rFri Oct  9 19:00:17.532 UTC\r\nNo configuration changes to commit.\r\nRP/0/RP0/CPU0:")
    Configuration failed on P2: ('sub_command failure, patterns matched in the output:', ['^%\\s*[Ii]nvalid (command|input|number)'], 'service result', "\r\n\rRP/0/RP0/CPU0:terface Loopback0\r\n\r                           ^\r\n% Invalid input detected at '^' marker.\r\nRP/0/RP0/CPU0: description configured via pyATS Automation\r\n\r                                ^\r\n% Invalid input detected at '^' marker.\r\nRP/0/RP0/CPU0:commit\r\n\rFri Oct  9 19:00:17.667 UTC\r\nNo configuration changes to commit.\r\nRP/0/RP0/CPU0:")
    ```

**Module Conclusion:**
In this module, you used pyATS to connect to IOS XR devices, apply interface configuration concurrently, and handle configuration errors.

</details>

</details>

<details>
<summary>Module 13. Mock Devices and Simulations with pyATS</summary>


**Objectives:** Learn how to use the **pyATS Mocking and Playback features** to develop and test network automation scripts without access to live hardware. You will learn how to record real device responses, convert them into offline mockup files, and replay those responses locally using both the CLI parser and an interactive mock shell. This capability allows engineers to safely simulate network environments for training, development, and CI/CD pipelines.

### Key Learning Objectives
* **Session Recording**: Use `pyats learn` with the `--record` flag to capture real device interactions.
* **Mock Database Creation**: Compile recorded live session text into a replayable offline YAML device profile using `unicon.playback.mock`.
* **Offline Parsing and Replay**: Execute parsing commands such as `show inventory` entirely offline against recorded data by using the `--replay` flag.
* **Interactive Mock Testing**: Launch standalone sandbox environments using `pyats shell` and `mock_device_cli` to test CLI interactions without access to the live network.

<details>
<summary>Lab 13. Working with pyATS Mock Devices and Simulation</summary>


Create mock device data.

1.  Goto the lab folder, activate the `pyats` virtual environment and read the environment variables:
    ```shell
    cd ~/pyats-lab
    source pyats/bin/activate
    export $(cat ~/pyats-lab/.env | xargs)

    cd ~/pyats-lab/lab13
    ```

1.  Have pyats `learn` and `record` everything it can on the device `DC1-NX9k001`, put raw interaction/recording log captured from a live network device in folder `mock`, and put the device outputs to folder `learn_all`.

    This command interrogates a live network device (DC1-NX9k001) to snapshot its current operational state and records the entire interactive CLI session (the exact commands sent and the device's raw text responses) into a local folder.
    ```shell
    pyats learn all --devices DC1-NX9k001 --testbed-file ~/pyats-lab/testbed.yaml --record mock --output learn_all
    ```
    ```shell
    Learning '['acl', 'arp', 'bgp', 'device', 'dot1x', 'eigrp', 'fdb', 'hsrp', 'igmp', 'interface', 'isis', 'lag', 'lisp', 'lldp', 'management', 'mcast', 'mld', 'msdp', 'nd', 'ntp', 'ospf', 'pim', 'platform', 'prefix_list', 'rip', 'route_policy', 'routing', 'static_routing', 'stp', 'terminal', 'utils', 'vlan', 'vrf', 'vxlan', 'config']' on devices '['DC1-NX9k001']'
    ```

1.  The resulting `learn_all` directory stores the structured text payloads. This data is used by tools like `unicon.playback` to simulate a responsive CLI agent that mimics a real Cisco NX-OS device for testing script logic. 
    ```shell
    ls learn_all
    ```
    ```shell
    acl_nxos_DC1-NX9k001_console.txt       hsrp_nxos_DC1-NX9k001_console.txt        mld_nxos_DC1-NX9k001_console.txt           route_policy_nxos_DC1-NX9k001_ops.txt
    acl_nxos_DC1-NX9k001_ops.txt           hsrp_nxos_DC1-NX9k001_ops.txt            mld_nxos_DC1-NX9k001_ops.txt               routing_nxos_DC1-NX9k001_console.txt
    ...
    ```
    And the folder `mock` for device `DC1-NX9k001` which is the raw output.
    ```shell
    ls mock
    DC1-NX9k001
    ```

1.  Create a mock device profile using `unicon.playback.mock` from the input `recorded-data mock/DC1-NX9k001` and output to `mock-DC1-NX9k001/device.yaml`.

    This command processes a folder of raw, recorded CLI interactions `mock/DC1-NX9k001` and automatically compiles them into a structured "mock database" file device.yaml.

    It maps every command that was sent during the recording to its exact text output, effectively creating an offline lookup dictionary for that specific device.

    ```shell
    python -m unicon.playback.mock --recorded-data mock/DC1-NX9k001 --output mock-DC1-NX9k001/device.yaml
    ```

1.  Observe the resulting mock device `mock-DC1-NX9k001/device.yaml`.
    ```shell
    ls mock-DC1-NX9k001
    device.yaml
    ```

1.  Examine the recorded data in the mock device
    ```shell
    cat mock-DC1-NX9k001/device.yaml
    ```

Now the mock device is ready to be used for regular `pyats` purpose.

Use `pyats` CLI command against the mock device.

1.  You can use `pyats parse` command on a mock device using this special flag `--replay` to specify the mock device folder.  
    Note that option `--device DC1-NX9k001` is pointing to the mock device in the mock folder we created.
    ```shell
    pyats parse "show inventory" --device DC1-NX9k001 --replay mock --testbed-file ~/pyats-lab/testbed.yaml --output mock-DC1-NX9k001-show_inventory
    ```
    See the output as if it is connecting to a real device.
    ```shell
    DC1-NX9k001# 

    +++ DC1-NX9k001: execute command 'show inventory' +++
    show inventory
    NAME: "Chassis",  DESCR: "Nexus9000 C9300v Chassis"              
    PID: N9K-C9300v          ,  VID:     ,  SN: 9MG3GIUI0PE          

    NAME: "Slot 1",  DESCR: "Nexus 9000v 64 port Ethernet Module"   
    PID: N9K-X9364v          ,  VID:     ,  SN: 96T6LIAPUE0          

    NAME: "Slot 27",  DESCR: "Nexus 9000v 64 port Ethernet Module"   
    PID: N9K-vSUP            ,  VID:     ,  SN: 99ZQ94LPRP6
    100%|███████████████████████████████████████████████████| 1/1 [00:00<00:00,  1.14it/s]
    +==============================================================================+
    | Genie Parse Summary for DC1-NX9k001                                          |
    +==============================================================================+
    |  Connected to DC1-NX9k001                                                    |
    |  -  Log: mock-DC1-NX9k001-show_inventory/connection_DC1-NX9k001.txt          |
    |------------------------------------------------------------------------------|
    |  Parsed command 'show inventory'                                             |
    |  -  Parsed structure: mock-DC1-NX9k001-show_inventory/DC1-NX9k001_show-      |
    | inventory_parsed.txt                                                         |
    |  -  Device Console:   mock-DC1-NX9k001-show_inventory/DC1-NX9k001_show-      |
    | inventory_console.txt                                                        |
    |------------------------------------------------------------------------------|
    ```

1.  Observe the resulting folder and files generated by the `pyats parse "show inventory"` command on mock device `mock-DC1-NX9k001`.
    ```shell
    ls -1 mock-DC1-NX9k001-show_inventory
    DC1-NX9k001_show-inventory_console.txt
    DC1-NX9k001_show-inventory_parsed.txt
    connection_DC1-NX9k001.txt
    ```

Use `pyats` shell utility

1.  You can also simulate `pyats shell` on the mock device. It require the following testbed YAML file.  

    ```shell
    cat testbed-mock.yaml
    ```
    
    The `protocol: mock` setting tells pyATS to use a simulated device, and the `command` starts `mock_device_cli` with the recorded data in `mock-DC1-NX9k001`. The initialization commands set the mock CLI's initial state: `term length 0` disables paging so command output is not interrupted, and `term width 0` prevents lines from wrapping. The config initialization command prepares the mock console's configuration mode.
    ```yaml
    testbed:
        name: My mock devices testbed

    devices:
        DC1-NX9k001:
            type: switch
            os: nxos
            connections:
                console:
                    command: mock_device_cli --os nxos --mock_data_dir mock-DC1-NX9k001  --state execute
                    protocol: mock
                    arguments:
                      init_exec_commands:
                        - term length 0
                        - term width 0
                      init_config_commands:
                        - line console 0
    ```

1.  Now we can use `pyats shell` on the mock device
    ```shell
    pyats shell --devices DC1-NX9k001 --testbed-file testbed-mock.yaml
    ```

1.  Try these commands, it responses just like a real device.

    ```python
    testbed.devices
    nx = testbed.devices['DC1-NX9k001']
    nx.connect()
    nx.execute('show inventory')
    ```

1.  Exit the pyATS shell.

    ```python
    exit()
    ```

Simulate device console access (with limitation)

1.  You can login to a simulatied mock device

    **Note:** There is limitation that you can only issue the commands listed in `show ?` 
    ```shell
    mock_device_cli --os nxos --mock_data_dir mock-DC1-NX9k001 --state connect
    ```

    ```shell
    Trying mock_device ...
    Connected to mock_device.
    Escape character is '^]'.

    [Hit Enter again]

    ```

    ```shell
    switch#show inventory
    NAME: "Chassis",  DESCR: "Nexus9000 C9300v Chassis"              
    PID: N9K-C9300v          ,  VID:     ,  SN: 9MG3GIUI0PE          

    NAME: "Slot 1",  DESCR: "Nexus 9000v 64 port Ethernet Module"   
    PID: N9K-X9364v          ,  VID:     ,  SN: 96T6LIAPUE0          

    NAME: "Slot 27",  DESCR: "Nexus 9000v 64 port Ethernet Module"   
    PID: N9K-vSUP            ,  VID:     ,  SN: 99ZQ94LPRP6

    ```

    ```shell
    switch#show vlan

    VLAN Name                             Status    Ports
    ---- -------------------------------- --------- -------------------------------
    1    default                          active    Po1, Po100, Eth1/3, Eth1/4
                                                    Eth1/5, Eth1/6, Eth1/7, Eth1/8
                                                    Eth1/9, Eth1/10, Eth1/11
                                                    Eth1/12, Eth1/13, Eth1/14
                                                    Eth1/15, Eth1/16, Eth1/17
                                                    Eth1/18, Eth1/19, Eth1/20
                                                    Eth1/21, Eth1/22, Eth1/23
                                                    Eth1/24, Eth1/25, Eth1/26
                                                    Eth1/27, Eth1/28, Eth1/29
                                                    Eth1/30, Eth1/31, Eth1/32
                                                    Eth1/33, Eth1/34, Eth1/35
                                                    Eth1/36, Eth1/37, Eth1/38
                                                    Eth1/39, Eth1/40, Eth1/41
                                                    Eth1/42, Eth1/43, Eth1/44
                                                    Eth1/45, Eth1/46, Eth1/47
                                                    Eth1/48, Eth1/49, Eth1/50
                                                    Eth1/51, Eth1/52, Eth1/53
                                                    Eth1/54, Eth1/55, Eth1/56
                                                    Eth1/57, Eth1/58, Eth1/59
                                                    Eth1/60, Eth1/61, Eth1/62
                                                    Eth1/63, Eth1/64
    100  VLAN0100                         active    Po1, Po100, Eth1/4, Eth1/5
                                                    Eth1/10, Eth1/11

    VLAN Type         Vlan-mode
    ---- -----        ----------
    1    enet         CE     
    100  enet         CE     

    Remote SPAN VLANs
    -------------------------------------------------------------------------------

    Primary  Secondary  Type             Ports
    -------  ---------  ---------------  -------------------------------------------
    ```

1.  Exit with `Ctrl + D`

     `Ctrl + D`

**Module Conclusion:**
In this module, you recorded live device interactions, built a mock device profile, and used replay and mock CLI tools to test pyATS workflows without connecting to the live device.

</details>

</details>

<details>
<summary>Module 14. Integrating with Jinja2 Templates</summary>

**Objectives:** This lab demonstrates how to decouple network configuration from Python code by combining the **pyATS framework** with **Jinja2 templating**. You will learn how to inject structured variables from a data file into a reusable configuration blueprint, render a tailored multi-line configuration, and push it to a target device with pyATS. This approach mirrors real-world Infrastructure as Code (IaC) deployment practices.

Without a template, automation engineers often embed device configuration directly in Python and duplicate similar command strings for different interfaces or devices. This mixes configuration data with program logic, making updates error-prone and difficult to scale. Jinja2 helps by keeping the template reusable and the device-specific values in structured data.

### Key Benefits
* **Separation of Concerns**: Move raw configuration syntax into text templates while keeping data elements in separate variable files.
* **Code Reusability**: Use the same automation script to configure any device or interface by changing the input data.
* **Scalability**: Simplify the configuration of many repetitive structural elements, such as interfaces or VLANs, using template loops.

<details>
<summary>Lab 14. Deploying Device Configuration with Jinja2 Templates</summary>


### Component Architecture and File Breakdown

* **`interface_config.j2` (The Template)**
  A Jinja2 template file containing Cisco CLI layout blocks and loop logic. It iterates over a dynamically passed list of interfaces and renders clear interface names and descriptions without hardcoding each value.

* **`interfaces.yaml` (The Variables)**
  A human-readable data file containing the structured inputs for the configuration. It stores the exact target interface names and intended descriptions while keeping configuration logic separate.

* **`config_intf.py` (The Automation Engine)**
  The Python execution script that ties everything together. It initializes the pyATS testbed mapping, loads the YAML data, passes it to the Jinja2 template engine, and deploys the rendered configuration to the target device.

### Steps
1.  Goto the lab folder, activate the `pyats` virtual environment and read the environment variables:
    ```shell
    cd ~/pyats-lab
    source pyats/bin/activate
    export $(cat ~/pyats-lab/.env | xargs)

    cd ~/pyats-lab/lab14
    ```

1.  Files needed
    ```shell
    tree ~/pyats-lab/lab14
    /home/student/pyats-lab/lab14
    ├── config_intf.py       # the script
    ├── interface_config.j2  # jinja2 template
    └── interfaces.yaml      # variables
    ```

1.  Examine the Jinja2 template logic file `interface_config.j2`
    ```shell
    cat interface_config.j2
    ```
    The template loops through the `interfaces` list and substitutes each interface's name and description to render the corresponding CLI configuration commands.

    ```python
    {% for intf in interfaces %}
    interface {{ intf.name }}
    description {{ intf.description }}
    {% endfor %}
    ```

1.  Examine the YAML variable file `interfaces.yaml`
    ```shell
    cat interfaces.yaml
    ```
    The `interfaces` list supplies one set of values for each template iteration. Each item's `name` and `description` fill `{{ intf.name }}` and `{{ intf.description }}`; for example, the first item renders as `interface Gi0/0` followed by `description Management`.

    ```yaml
    interfaces:
    - name: "Gi0/0"
        description: "Management"
    - name: "Gi1/0/1"
        description: "Connected to downstream switch"
    ```

1.  Examine the python script `config_intf.py`.
    ```shell
    cat config_intf.py
    ```
    The script loads the testbed and connects to `DC1-CORE9k-001`, reads the interface values from `interfaces.yaml`, and passes them to `interface_config.j2`. Jinja2 renders a configuration block for each interface, which the script then applies to the device with `device.configure()`.

    ```python
    import yaml
    from jinja2 import Environment, FileSystemLoader
    from pyats.topology import loader

    # 1. Load the pyATS testbed and connect to the router
    testbed = loader.load('../testbed.yaml')
    device = testbed.devices['DC1-CORE9k-001']
    device.connect()

    # 2. Read the interface variables from the YAML file
    with open('interfaces.yaml', 'r') as file:
        data = yaml.safe_load(file)

    # 3. Render the Jinja2 template
    env = Environment(loader=FileSystemLoader('.'))
    template = env.get_template('interface_config.j2')
    rendered_config = template.render(data)

    # 4. Push the rendered configuration block directly to the device
    device.configure(rendered_config)
    ```

1. Push configuration with pyATS script `config_intf.py`
    ```shell
    python config_intf.py
    ```

1.  Observe the Python script output
    ```
    config term
    Enter configuration commands, one per line.  End with CNTL/Z.
    DC1-CORE9k-001(config)#
    DC1-CORE9k-001(config)#interface Gi0/0
    DC1-CORE9k-001(config-if)# description Management
    DC1-CORE9k-001(config-if)#
    DC1-CORE9k-001(config-if)#interface Gi1/0/1
    DC1-CORE9k-001(config-if)# description Connected to downstream switch
    DC1-CORE9k-001(config-if)#
    DC1-CORE9k-001(config-if)#end
    ```

1.  Verify the interfaces description successfully configured in `DC1-CORE9k-001`.
    ```shell
    ssh cisco@10.10.202.11
    (cisco@10.10.202.11) Password: 

    DC1-CORE9k-001#show interfaces description 
    Interface                      Status         Protocol Description
    Vl1                            admin down     down     
    Gi0/0                          up             up       Management
    Gi1/0/1                        up             up       Connected to downstream switch
    ...
    DC1-CORE9k-001#exit
    Connection to 10.10.202.11 closed by remote host.
    ```

    For future interface-description changes, update the values in the YAML file and reuse the template. Keeping configuration data separate from the script makes changes easier to review and reuse. This pattern can also be integrated into a CI/CD pipeline as part of an Infrastructure as Code workflow.

**Module Conclusion:**
In this module, you separated interface configuration data from its Jinja2 template, rendered the configuration, and applied it to a device with pyATS.

</details>

</details>

<details>
<summary>Module 15. pyATS with RESTCONF</summary>


**Objectives:** In this lab, you will use pyATS with a RESTCONF connection to retrieve structured interface information from a Cisco device, review the IETF interfaces YANG model data, and learn how to query operational state from a network device using an API-based approach.

This module introduces a modern, API-driven method for collecting network data. Instead of using CLI-only commands, pyATS can connect to a device through the RESTCONF interface and fetch structured JSON data representing interfaces, IP addresses, and other attributes. This approach is especially useful when you want to automate data collection in a format that is easier to parse and integrate into scripts.

<details>
<summary>Lab 15. Retrieve Device Interface Information with pyATS and RESTCONF</summary>


### Steps
1.  Go to the lab folder, activate the `pyats` virtual environment, and export the environment variables:
    ```shell
    cd ~/pyats-lab
    source pyats/bin/activate
    export $(cat ~/pyats-lab/.env | xargs)

    cd ~/pyats-lab/lab15
    ```

1.  Examine the `testbed.yaml` file and pay attention to the `rest` connection definition.  
    ```shell
    cat testbed.yaml
    ```
    This connection tells pyATS how to reach the device over HTTPS using the RESTCONF interface.
    ```yaml
    devices:
      DC1-CORE9k-001:
        os: iosxe
        platform: cat9k
        type: switch
        connections:
          rest:
            protocol: https
            ip: 10.10.202.11
            port: 443
            class: rest.connector.Rest
            verify: False
    ```

1.  The target device, `DC1-CORE9k-001`, must have RESTCONF enabled. It is already enabled for this lab.
    ```shell
    ip ssh version 2
    ip http server
    ip http secure-server
    ip http authentication local
    restconf
    ```

1.  Review the Python script `get_intf_restconf.py`.  
    ```shell
    cat get_intf_restconf.py
    ```
    This script loads the testbed, connects to the device, sends a RESTCONF GET request to the IETF interfaces data model, and prints the returned JSON payload.
    ```python
    from genie.testbed import load
    import urllib3

    # Suppress self-signed certificate warnings if applicable
    urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

    # Load the testbed topology file
    testbed = load("testbed.yaml")
    device = testbed.devices["DC1-CORE9k-001"]

    # Connect to the device
    device.connect()

    # Define RESTCONF headers for JSON output
    headers = {
        "Accept": "application/yang-data+json",
        "Content-Type": "application/yang-data+json",
    }

    # Perform a GET request for interface details using IETF YANG model
    response = device.get(
        "/restconf/data/ietf-interfaces:interfaces",
        headers=headers,
    )

    # Parse and display the returned JSON data
    if response.status_code == 200:
        interface_data = response.json()
        print("Successfully retrieved interface information:")
        import pprint

        pprint.pprint(interface_data)
    else:
        print(f"Failed to fetch data. Status Code: {response.status_code}")
    ```

1.  Run the Python script `get_intf_restconf.py`.
    ```shell
    python get_intf_restconf.py
    ```

1.  Observe the Python script output.  
    The output returns a structured JSON response containing interface information such as interface name, type, admin status, and IPv4 details. This confirms that pyATS can query a device through RESTCONF and return data in a machine-readable format.
    ```
    Successfully retrieved interface information:
    {'ietf-interfaces:interfaces': {'interface': [{'enabled': True,
                                                  'ietf-ip:ipv4': {'address': [{'ip': '10.10.202.11',
                                                                                'netmask': '255.255.255.0'}]},
                                                  'ietf-ip:ipv6': {},
                                                  'name': 'GigabitEthernet0/0',
                                                  'type': 'iana-if-type:ethernetCsmacd'},
    ...
    ```

    By combining RESTCONF with pyATS, you can collect structured device data through an API, then validate it in repeatable tests or pass it to other automation workflows. Because the response is structured JSON rather than raw CLI text, scripts can access interface properties directly without relying on fragile text parsing.
     
**Module Conclusion:**
In this module, you connected to a device through RESTCONF, queried the IETF interfaces YANG data, and inspected the structured JSON response returned by pyATS.

</details>

</details>

<details>
<summary>Module 16. Triggering pyATS Automation from a Webhook Alert</summary>


**Objectives:** In this lab, you will learn how to connect an external alerting system to a lightweight webhook listener and trigger a pyATS automation workflow when a device interface goes down. You will simulate an alert event, pass the device and interface details to a FastAPI listener, and use pyATS to investigate the issue and remediate it automatically.

pyATS itself does not provide a native listener or webhook endpoint. Instead, it can be integrated with an API service such as FastAPI, which receives alert data from monitoring tools and starts a pyATS job in response. This pattern is useful for real-world incident response workflows, where monitoring systems detect a fault and automation takes immediate action.

The overall flow is as follows: when an interface goes down, an alerting system such as Prometheus with Alertmanager detects the issue and sends an HTTP webhook with a JSON payload to a listener. The listener then invokes a pyATS job and passes along the relevant device and interface information so that the automation can investigate and remediate the problem.

```text
[Alert System detects a down interface]
                |
                |  Sends HTTP webhook (JSON payload)
                V
     [Listener API (FastAPI)]  (listener_app.py)
                |
                V
     [pyATS Automation Workflow]  (interface_remediation_job.py, interface_script.py)
```

<details>
<summary>Lab 16. Trigger a pyATS Job from an Alert Webhook and Remediate a Down Interface</summary>


In this lab, you will shut down an interface on `P1` to simulate an outage. The lab's monitoring system is expected to detect the interface-down event and send a webhook alert to `listener_app.py`. The listener then starts the pyATS job `interface_remediation_job.py`, which investigates the issue and restores the interface.

### Steps
1.  Go to the lab folder, activate the `pyats` virtual environment, and export the environment variables:
    ```shell
    cd ~/pyats-lab
    source pyats/bin/activate
    export $(cat ~/pyats-lab/.env | xargs)

    cd ~/pyats-lab/lab16
    ```

1.  Review the `listener_app.py` file, which is a simple FastAPI listener that invokes the pyATS job when it receives a webhook.
    ```shell
    cat listener_app.py
    ```

    You do not need to understand this Python code in detail. For this lab, know that `listener_app.py` is a standalone FastAPI application (not a pyATS test class) that receives webhook alerts and starts the pyATS remediation job when it detects an actionable interface-down alert.


1.  Review the `interface_remediation_job.py` file, which acts as the pyATS job runner and calls the remediation script.
    ```shell
    cat interface_remediation_job.py
    ```
    ```python
    import os
    from ats.easypy import run
    from genie.testbed import load

    def main():
        # Find the location of the script in relation to the job file
        testscript = 'interface_script.py'
        testbed = load('~/pyats-lab/testbed-withTopology.yaml')

        # Execute the testscript
        run(testscript=testscript, pyats_testbed = testbed)
    ```

1.  Review the `interface_script.py` file, which contains the actual investigation and remediation logic.
    ```shell
    cat interface_script.py
    ```

    The script reads the target device and interface passed by the webhook job, connects to the device, and checks the interface's operational status. If the interface is down, it applies `no shutdown`; if it is already up, it skips the change. It disconnects from the device during cleanup.


1.  Set up the FastAPI app as the webhook listener.
    1.  Open a second terminal.
        ```shell
        ssh student@10.10.202.2  # pyats server IP
        ```
        ```shell
        cd ~/pyats-lab
        source pyats/bin/activate
        export $(cat ~/pyats-lab/.env | xargs)

        cd ~/pyats-lab/lab16
        ```

    1.  Install the required Python modules needed for FastAPI.
        ```shell
        pip install -r requirements.txt
        ```

    1.  Start the webhook listener in the foreground.
        ```shell
        python listener_app.py
        ```
        ```
        Starting Webhook Server...
        INFO:     Will watch for changes in these directories: ['/home/student/pyats-lab/lab16']
        INFO:     Uvicorn running on http://0.0.0.0:8000 (Press CTRL+C to quit)
        INFO:     Started reloader process [99458] using WatchFiles
        INFO:     Started server process [99460]
        INFO:     Waiting for application startup.
        INFO:     Application startup complete.
        ```
        Keep this terminal open.

1.  Simulate an OSPF neighbor failure on `P1`:
    1.  Open a third terminal, SSH to the pyats, and then SSH to `P1`.
        ```shell
        ssh cisco@10.10.202.42
        ```

    1.  On `P1`, disable interface `GigabitEthernet0/0/0/0`.
        ```shell
        RP/0/RP0/CPU0:P1#conf t
        RP/0/RP0/CPU0:P1(config)#int gi0/0/0/0
        RP/0/RP0/CPU0:P1(config-if)#shut
        RP/0/RP0/CPU0:P1(config-if)#commit
        RP/0/RP0/CPU0:P1(config-if)#end
        ```
        ```shell
        RP/0/RP0/CPU0:P1#show ip interface brief 

        Interface                      IP-Address      Status          Protocol Vrf-Name
        Loopback0                      1.0.100.1       Up              Up       default 
        MgmtEth0/RP0/CPU0/0            10.10.202.42    Up              Up       default 
        GigabitEthernet0/0/0/0         1.100.7.1       Shutdown        Down     default 
        ```
        ```shell
        RP/0/RP0/CPU0:P1#show ip ospf neighbor gi0/0/0/0
        [empty output since interface is down]
        ```

        Keep this terminal open in configuration mode so that you can check the interface is restored later.

1.  Goto the FastAPI webhook listener terminal, within a few minutes, the alert system should detect the outage and send a webhook alert to the FastAPI app, which will invokes the pyATS job to remediate the issue. 

    Note:

    1.  If you waited over 5 minutes with nothing happened in the FastAPI app terminal, the alert system maybe having an issue.
        ```shell
        Starting Webhook Server...
        INFO:     Will watch for changes in these directories: ['/home/student/pyats-lab/lab16']
        INFO:     Uvicorn running on http://0.0.0.0:8000 (Press CTRL+C to quit)
        INFO:     Started reloader process [99458] using WatchFiles
        INFO:     Started server process [99460]
        INFO:     Waiting for application startup.
        INFO:     Application startup complete.

        [Nothing happening over 5 minutes]
        ```

    1.  You can manually simulate to send a webhook call to the FastAPI webhook listener by doing this.
    
        From your own computer, send this simulated webhook call to FastAPI webhook listener.
        ```shell
        curl -X POST http://10.10.202.2:8000/webhook   -H "Content-Type: application/json"   -d '{
            "status": "firing",
            "receiver": "webhook_receiver",
            "alerts": [
            {
                "status": "firing",
                "labels": {
                "alertname": "NetworkInterfaceDown",
                "instance": "P1",
                "ifName": "GigabitEthernet0/0/0/0",
                "severity": "critical"
                },
                "annotations": {
                "summary": "Interface GigabitEthernet0/0/0/0 is DOWN",
                "description": "Device P1 reports interface GigabitEthernet0/0/0/0 has changed status to down."
                }
            }
            ]
        }'
        ```

1.  Check the FastAPI webhook listener output to confirm that the request was accepted and that the pyATS remediation job was triggered.
    ```shell
    Starting Webhook Server...
    INFO:     Will watch for changes in these directories: ['/home/student/pyats-lab/lab16']
    INFO:     Uvicorn running on http://0.0.0.0:8000 (Press CTRL+C to quit)
    INFO:     Started reloader process [99458] using WatchFiles
    INFO:     Started server process [99460]
    INFO:     Waiting for application startup.
    INFO:     Application startup complete.



    INFO:     127.0.0.1:35262 - "POST /webhook HTTP/1.1" 202 Accepted
    🚀 Launching pyATS remediation job for P1 on GigabitEthernet0/0/0/0...

    ...

    2026-08-21T00:30:38: %SCRIPT-INFO: 🩺 Investigating GigabitEthernet0/0/0/0 on P1...

    ...

    2026-08-21T00:30:39: %SCRIPT-INFO: ⚠️  Interface GigabitEthernet0/0/0/0 is currently down. Sending 'no shutdown'...
    2026-08-21T00:30:40: %SCRIPT-INFO: 🔧 Configuration applied successfully:
    2026-08-21T00:30:40: %SCRIPT-INFO: interface GigabitEthernet0/0/0/0
    2026-08-21T00:30:40: %SCRIPT-INFO: RP/0/RP0/CPU0:no shutdown

    ...

    2026-08-21T00:30:41: %EASYPY-INFO: +------------------------------------------------------------------------------+
    2026-08-21T00:30:41: %EASYPY-INFO: |                             Task Result Details                              |
    2026-08-21T00:30:41: %EASYPY-INFO: Task-1: interface_script                                                  PASSED
    2026-08-21T00:30:41: %EASYPY-INFO: |-- common_setup                                                          PASSED
    2026-08-21T00:30:41: %EASYPY-INFO: |   `-- setup_device_parameters                                           PASSED
    2026-08-21T00:30:41: %EASYPY-INFO: |-- GatherFacts                                                           PASSED
    2026-08-21T00:30:41: %EASYPY-INFO: |   |-- connect                                                           PASSED
    2026-08-21T00:30:41: %EASYPY-INFO: |   `-- gather_interface_logs                                             PASSED
    2026-08-21T00:30:41: %EASYPY-INFO: |-- Remediation                                                           PASSED
    2026-08-21T00:30:41: %EASYPY-INFO: |   `-- remediate_interface                                               PASSED
    2026-08-21T00:30:41: %EASYPY-INFO: `-- common_cleanup                                                        PASSED
    2026-08-21T00:30:41: %EASYPY-INFO:     `-- disconnect_from_devices                                           PASSED

    ```

1.  Stop the FastAPI webhook listener by pressing:

    `Ctrl + C`

1.  In the `P1` terminal, check that the interface and OSPF neighbor `GigabitEthernet0/0/0/0` is successfully restored.
    ```shell
    RP/0/RP0/CPU0:P1#show ip interface brief

    Interface                      IP-Address      Status          Protocol Vrf-Name
    Loopback0                      1.0.100.1       Up              Up       default 
    MgmtEth0/RP0/CPU0/0            10.10.202.42    Up              Up       default 
    GigabitEthernet0/0/0/0         1.100.7.1       Up              Up       default 
    ```
    ```shell
    RP/0/RP0/CPU0:P1#show ip ospf neighbor gi0/0/0/0
    Neighbors for OSPF 1

    Neighbor ID     Pri   State           Dead Time   Address         Interface
    1.0.100.4       1     FULL/  -        00:00:38    1.100.7.2       GigabitEthernet0/0/0/0
        Neighbor is up for 00:00:38
    ```

1.  PyATS have successfully remediated the OSPF issue.

**Module Conclusion:**
In this module, you traced how an interface alert can reach a FastAPI webhook listener, trigger a pyATS job, and automatically investigate and restore a down interface.

</details>

</details>

<details>
<summary>Module 17. Integrating pyATS with a GitLab CI/CD Pipeline</summary>


Without Git and a CI/CD pipeline, network teams may apply configuration changes manually and inconsistently across devices. Changes can go unreviewed, configurations can drift from the intended standard, and teams may lack a reliable history for tracing or reverting a deployment.

**Objectives:** By the end of this module, you will be able to:

- Configure a GitLab CI/CD pipeline to run a pyATS script when the standard banner file changes on the default branch.
- Store device login credentials as GitLab CI/CD variables rather than in the repository.
- Verify that the pipeline updates the login banner on the IOS XR devices.

This module focuses on the CI/CD workflow rather than teaching GitLab administration. The lab files are prepared for you; you will create a GitLab project, push the files, configure the required CI/CD variables, and trigger the deployment by changing the banner file.

```text
[Define or modify the standard banner for IOS XR devices]
                                        |
                                        | Commit and push the change to GitLab
                                        v
                 [GitLab CI/CD runner executes the pyATS script]
                          (as defined in .gitlab-ci.yml)
                                        |
                                        v
                 [IOS XR devices have the updated standard banner]
```

<details>
<summary>Lab 17. Setting Up a GitLab CI/CD Pipeline to Deploy a Standard Banner</summary>


In this lab, you will create a new repository named `push-standard-banner`. When a change to `standard-banner.yaml` is committed and pushed to the default branch, the pipeline runs `update_device.py` to deploy the banner to the IOS XR devices. The GitLab runner must be configured and able to reach the devices over SSH.

### Steps
1.  Go to the lab folder, activate the `pyats` virtual environment, and export the environment variables:
    ```shell
    cd ~/pyats-lab
    source pyats/bin/activate
    export $(cat ~/pyats-lab/.env | xargs)

    cd ~/pyats-lab/lab17
    ```

1.  Go to the prepared local working folder and copy in the testbed file for this lab:
    ```shell
    cd ~/pyats-lab/lab17/push-standard-banner

    cp ~/pyats-lab/testbed.yaml .
    ```

1.  Review all visiable and hidden files in the project directory:
    ```shell
    tree -a
    .
    ├── .gitlab-ci.yml        # CI/CD pipeline
    ├── README.md
    ├── standard-banner.yaml  # the standard banner deploy to the network devices
    ├── testbed.yaml          # the same pyATS testbed used throughtout this course
    └── update_device.py      # pyATS script to configure device banners
    ```

1.  Inspect the standard banner in `standard-banner.yaml`:
    ```shell
    cat standard-banner.yaml
    ```
    ```yaml
    banner_text: |
      ============================================================
      UNAUTHORIZED ACCESS TO THIS NETWORK DEVICE IS PROHIBITED.
      All activities are monitored and recorded.
      ============================================================
    ```

1.  Review `.gitlab-ci.yml` to see when the pipeline runs and what the job does. The `deploy_banner` job runs only when a commit to the default branch changes `standard-banner.yaml`. A GitLab runner uses the `python:3.10-slim` image, installs the OpenSSH client and the required Python packages (`pyats`, `genie`, and `pyyaml`), then runs `update_device.py`. The script reads the banner from `standard-banner.yaml` and applies it to the IOS XR devices in the testbed (P1, P2, and P3).

    ```shell
    cat .gitlab-ci.yml
    ```
    ```yaml
    stages:
      - deploy

    deploy_banner:
      stage: deploy
      image: python:3.10-slim
      before_script:
        # Update the package manager and install the native ssh client
        - apt-get update -y && apt-get install -y openssh-client
      script:
        - pip install pyats genie pyyaml
        - python update_device.py
      rules:
        # Run this job only when standard-banner.yaml changes on the default branch
        - if: $CI_COMMIT_BRANCH == $CI_DEFAULT_BRANCH
          changes:
            - standard-banner.yaml
    ```

1.  Review `update_device.py`, the script called by the pipeline. Note the environment variables it reads; you will define these as GitLab CI/CD variables in a later step.
    ```shell
    cat update_device.py
    ```
    ```python
        # Read pipeline variables
        username = os.getenv('PYATS_USERNAME')
        password = os.getenv('PYATS_PASSWORD')
    ```

1.  Now let's create a new repository (repo) `push-standard-banner` to Gitlab.

    1.  Go into the local folder to be managed by Git as local repo
        ```shell
        cd ~/pyats-lab/lab17/push-standard-banner
        ```
    1.  Remove any old git config and credentials
        ```shell
        rm -rf .git
        rm -f ~/.gitconfig
        rm -f ~/.git-credentials
        ```
    1.  Setup this git parameters
        ```shell
        git config --global user.email "student@noemail.com"
        git config --global user.name "student"
        git config --global credential.helper store  # this will cache the Gitlab credential
        ```
    1.  Initialize this directory to be tracked by Git and make the default branch `main`.
        ```shell
        git init -b main
        git remote add origin http://10.10.202.51/student/push-standard-banner.git
        ```
    1.  Stage and save current changes
        ```shell
        git add .
        git commit -m "Initial commit for repo"
        ```
    1.  Uploads your local commits to the remote Gitlab repo
        ```shell
        git push --set-upstream http://10.10.202.51/student/push-standard-banner main
        Username for 'http://10.10.202.51': student
        Password for 'http://student@10.10.202.51': <Gitlab password of student>
        ```

1.  Login to Gitlab http://10.10.202.51 you should see the newly created repo with all the files.
    ![](./Lab_Guide-images/media/gitlab-login.png)

1.  The initial CI/CD pipeline should run, but it will fail because the `PYATS_USERNAME` and `PYATS_PASSWORD` variables have not yet been defined in GitLab. Click the failed pipeline status icon to open the pipeline, then select the failed job to review its output and confirm that the credentials are missing.

    ![](./Lab_Guide-images/media/gitlab-cicd_failed_1.png)

1.  Add the required variables to the GitLab project:

    1.  Click on the project `student/push-standard-banner`. In the left menu bar, goto `Settings` > `CI/CD`  
        ![](./Lab_Guide-images/media/gitlab-var_1.png)

    1.  Expand section `Variables`, scroll to `Project variables` `CI/CD Variables`, click `Add variable`  
        ![](./Lab_Guide-images/media/gitlab-var_2.png)

    1.  Select `Visibility: Visible`. Enter the Key `PYATS_USERNAME` and Value `cisco`, submit by clicking `Add variable` button.  
        ![](./Lab_Guide-images/media/gitlab-var_3.png)

    1.  Select `Visibility: Masked`. Enter the Key `PYATS_PASSWORD` and Value `cisco123`, submit by clicking `Add variable` button.  
        ![](./Lab_Guide-images/media/gitlab-var_4.png)

    1.  See the variables are created.  
        ![](./Lab_Guide-images/media/gitlab-var_5.png)

1.  Modify the standard banner to whatever you like, then save the file.
    ```shell
    nano standard-banner.yaml
    ```

    In nano, press `Ctrl + O`, then `Enter` to save, and `Ctrl + X` to exit.

1.  Review the status and changes before committing it:
    ```shell
    git status
    ```
    ```shell
    On branch main
    Changes not staged for commit:
      (use "git add <file>..." to update what will be committed)
      (use "git restore <file>..." to discard changes in working directory)
      modified:   standard-banner.yaml

    no changes added to commit (use "git add" and/or "git commit -a")
    ```
    ```shell
    git diff
    ```
    ```shell
    diff --git a/standard-banner.yaml b/standard-banner.yaml
    index c33a5f8..9182178 100644
    --- a/standard-banner.yaml
    +++ b/standard-banner.yaml
    @@ -1,5 +1,5 @@
    banner_text: |
      ============================================================
      UNAUTHORIZED ACCESS TO THIS NETWORK DEVICE IS PROHIBITED.
    -  All activities are monitored and reported.
    +  All activities are monitored and reported!!
      ============================================================
    ```

1.  Stage, commit, and push the banner change to GitLab:
    ```shell
    git add .
    git commit -m "modified standard banner"
    git push origin main
    ```
    ```shell
    [main b082167] modified standard banner
    1 file changed, 1 insertion(+), 1 deletion(-)
    Enumerating objects: 5, done.
    Counting objects: 100% (5/5), done.
    Delta compression using up to 2 threads
    Compressing objects: 100% (3/3), done.
    Writing objects: 100% (3/3), 287 bytes | 287.00 KiB/s, done.
    Total 3 (delta 2), reused 0 (delta 0), pack-reused 0
    To http://10.10.202.51/student/push-standard-banner.git
      42ad15e..b082167  main -> main
    ```

1.  In GitLab, open the `push-standard-banner` project and select the pipeline status icon to view the CI/CD pipeline. Open the `deploy_banner` job to follow its progress as the runner prepares its environment and executes `update_device.py`. Confirm that the job completes successfully.

    1.  In repo `push-standard-banner`, click the Build status circle blue icon near the right side.  
        ![](./Lab_Guide-images/media/gitlab-cicd_pass_1.png)

    1.  In the Pipeline page, click the `deploy_banner` icon to see the Job detail.  
        ![](./Lab_Guide-images/media/gitlab-cicd_pass_2.png)

    1.  In the Job page, see the detail outputs. Note that the pyATS script `update_device.py` got executed and the devices get their banners updated.  
        ![](./Lab_Guide-images/media/gitlab-cicd_pass_3.png)

1.  Verify that the updated banner appears when you connect to each IOS XR device over SSH:
    ```shell
    ssh cisco@10.10.202.42

    ============================================================
    UNAUTHORIZED ACCESS TO THIS NETWORK DEVICE IS PROHIBITED.
    All activities are monitored and reported!!
    ============================================================

    (cisco@10.10.202.42) Password:
    ```
    ```shell
    ssh cisco@10.10.202.43

    ============================================================
    UNAUTHORIZED ACCESS TO THIS NETWORK DEVICE IS PROHIBITED.
    All activities are monitored and reported!!
    ============================================================

    (cisco@10.10.202.43) Password:
    ```
    ```shell
    ssh cisco@10.10.202.43

    ============================================================
    UNAUTHORIZED ACCESS TO THIS NETWORK DEVICE IS PROHIBITED.
    All activities are monitored and reported!!
    ============================================================

    (cisco@10.10.202.44) Password: 
    ```

This pipeline demonstrates how CI/CD and Infrastructure as Code can manage standard device configurations from a version-controlled source. A shared golden template helps keep device configurations consistent, while GitLab merge requests let teammates review and approve changes before they reach the default branch and are deployed. Git also preserves the change history, making it easier to see what changed and when.

**Module Conclusion:**
In this module, you configured a GitLab CI/CD workflow to run a pyATS script when the standard banner changes, supplied device credentials as CI/CD variables, and verified banner deployment to the IOS XR devices.

</details>

</details>


## Reference

* pyATS documentation: https://pubhub.devnetcloud.com/media/pyats/docs/
* pyATS library (Genie) documentation: https://developer.cisco.com/docs/genie-docs/
* Api Browser: https://pubhub.devnetcloud.com/media/genie-feature-browser/docs/#/

* Quick Getting Started Guide: https://developer.cisco.com/docs/pyats-getting-started/
* Quick Development Guide: https://developer.cisco.com/docs/pyats-development-guide/


# Conclusion

You have learned how to build your automated tests using the pyATS framework.

These tools provide a wide variety of opportunities, and it's not hard to start using them.

This lab has introduced you to real-world examples and, we hope, has given you a head start on the automation of tests in your network.

The main points we wanted to emphasize in this lab include:

- Test automation for network operations is available today.
- It's easy to implement automation in your network, with little to no programming experience.
- pyATS is a rather simple and extensible framework for automation.


