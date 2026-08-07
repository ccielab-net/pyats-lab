# pyats-intro-lab

## Description
This repository contains both the Terraform (tf) component and the lab component.

The tf component deploys the "pyATS lab" on the target CML environment.

The lab component contains all the materials students need to complete the lab.

## Author
Eddie Chan, CCIE 5624

## Prerequisites
The CML environment must include an Ubuntu desktop node.

## How to run the lab deployment
Once the prerequisites are met, complete the following steps.

1. Clone this repository to the launch computer.
   ```bash
   cd path/to/folder
   git clone https://github.com/ccielab-net/pyats-lab.git

   cd path/to/folder/pyats-lab
   ```

2. Edit the `.env` file.
   ```bash
   cp .env-example .env
   nano .env

   TF_VAR_cml_address="https://10.10.10.20"
   TF_VAR_cml_username="admin"
   TF_VAR_cml_password="<cml password>"
   TF_VAR_jumpbox_outside_gw="gateway IP"
   TF_VAR_jumpbox_outside_ip_mask="x.x.x.x/bitmask"  # 10.10.10.x/23
   TF_VAR_github_token='the GitHub personal access token'
   ```

   The GitHub personal access token can be created here:
   ```text
   GitHub > profile photo > Settings > Developer settings > Personal access tokens > Fine-grained tokens > Permissions > Repository permissions > Contents > Read-only
   ```

3. Initialize Terraform, load the `.env` variables, and deploy the lab to CML.
   ```bash
   cd path/to/folder/pyats-lab

   terraform init    # only required initially

   export $(cat .env | xargs)
   terraform apply
   ```

4. Done. Go to CML; the lab should now be creating.

## Verify deployment
Perform the following steps to quickly verify the deployment.

### Verify lab reachability
Verify that SSH works using the credentials in the `.env` file.
```bash
ssh-keygen -R <jumpbox_outside_ip>; ssh student@<jumpbox_outside_ip>  # to jumpbox
```

## How to destroy the lab
You can completely remove the deployed lab that this deployment created in CML.
```bash
cd path/to/folder/pyats-lab
terraform destroy
```
