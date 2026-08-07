# pyats-intro-lab

## Description
This repository contains the Terraform (tf) component and the Lab compoent. 

The tf component is to deploy the "pyATS lab" on the target CML.

The Lab component has all the lab materials for the student to go throught the lab.

## Author
Eddie Chan, CCIE 5624

## Prerequisites
The CML must have a `ubuntu-desktop` node.

## How to run the lab deployment
Once the prerequisites are met, do the following.

1. Clone this repository to the launch computer.
    ```
    cd path/to/folder
    git clone https://github.com/ccielab-net/pyats-lab.git

    cd path/to/folder/pyats-lab
    ```

1. Edit the `.env` file.  
    ```
    cp .env-example .env
    nano .env

    TF_VAR_cml_address="https://10.10.10.20"
    TF_VAR_cml_username="admin"
    TF_VAR_cml_password="<cml password>"
    TF_VAR_jumpbox_outside_gw="gateway IP"
    TF_VAR_jumpbox_outside_ip_mask="x.x.x.x/bitmask"  # 10.10.10.x/23
    TF_VAR_github_token='the github Personal access token'
    ```

    The `github Personal access token` can be created here.
    ```
    GitHub "https://github.com/ccielab-net" > profile photo > settings > Developer Settings > Personal access tokens > Fine-grained tokens  > Permissoins > Repository permissions > Contents > Read-only
    ```

1. Initialize Terraform, load the `.env` variables, and deploy the lab to CML.  
    ```
    cd path/to/folder/pyats-lab

    terraform init    # only required initially

    export $(cat .env | xargs)
    terraform apply
    ```

1. Done. Go to CML; the lab should be creating.

## Verify deployment
Perform the following steps to quickly verify the deployment.

### Verify lab reachability

Verify that SSH works. Use the credentials in the `.env` file.
```
ssh-keygen -R <jumpbox_outside_ip>; ssh student@<jumpbox_outside_ip>  # to jumpbox
```

## How to destroy the lab
You can completely remove the deployed lab that this deployment created in CML.
```
cd path/to/folder/pyats-lab
terraform destroy
```
