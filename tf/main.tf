# To run this terraform
/*
  export $(cat .env | xargs)
  terraform apply
*/

# 1. Configure the Required Cisco DevNet CML2 Provider
terraform {
  required_providers {
    cml2 = {
      source  = "registry.terraform.io/ciscodevnet/cml2"
      version = "~> 0.8.0" # Use the latest matching version for your environment
    }
    null = {
      source  = "hashicorp/null"
      version = "~> 3.0"
    }
  }
}

# 2. Define Authentication Variables
variable "cml_address" {
  type        = string
  description = "The HTTPS URL of your CML instance (e.g., https://192.168.1.10)"
}

variable "cml_username" {
  type        = string
  description = "CML account username"
  default     = "admin"
}

variable "cml_password" {
  type        = string
  description = "CML account password"
  sensitive   = true
}

variable "jumpbox_outside_ip_mask" {
  type        = string
  description = "The outside IP address of the lab jumpbox"
}

variable "jumpbox_outside_gw" {
  type        = string
  description = "The outside Gateway address for the lab jumpbox"
}

# 3. Configure the Provider Instance
provider "cml2" {
  address     = var.cml_address
  username    = var.cml_username
  password    = var.cml_password
  skip_verify = true
}

# 4. Create the CML Lab via Import Mode
resource "cml2_lifecycle" "imported_lab" {
  # References your exported topology configuration file
  topology = templatefile("pyATS_Lab.yaml", {
    jumpbox_outside_ip_mask = var.jumpbox_outside_ip_mask
    jumpbox_outside_gw = var.jumpbox_outside_gw
  })

  # Instructs CML to turn on all lab nodes automatically
  state = "STARTED"

  # Instructs Terraform to wait (true) or not wait (false) for all nodes to be completely booted
  wait = false

  # Configure extended thresholds for long-running lab boot cycles
  timeouts = {
    create = "30m"
    update = "30m"
  }
}

/*
# 4b. Handle Pre-Destroy Actions (Stop and Wipe) via Null Resource
resource "null_resource" "cml_destroy_handler" {
  # Stash variables inside triggers so they are preserved for the destroy phase
  triggers = {
    address  = var.cml_address
    username = var.cml_username
    password = var.cml_password
    lab_id   = cml2_lifecycle.imported_lab.lab_id
  }

  provisioner "local-exec" {
    when    = destroy
    command = <<EOT
      echo "Fetching temporary API access token from CML..."
      TOKEN=$(curl -s -k -X POST "$CML_ADDRESS/api/v0/authenticate" -H "Content-Type: application/json" -d "{\"username\":\"$CML_USER\", \"password\":\"$CML_PWD\"}" | tr -d '"')
      
      if [ -z "$TOKEN" ] || [ "$TOKEN" = "Unauthorized" ]; then
        echo "Authentication failed! Skipping state lifecycle management."
        exit 1
      fi

      echo "Sending STOP command to CML Lab $LAB_ID..."
      curl -s -k -X PUT "$CML_ADDRESS/api/v0/labs/$LAB_ID/stop" -H "Authorization: Bearer $TOKEN"
      
      echo "Waiting 30 seconds for nodes to fully power off..."
      sleep 30
      
      echo "Sending WIPE command to CML Lab $LAB_ID..."
      curl -s -k -X PUT "$CML_ADDRESS/api/v0/labs/$LAB_ID/wipe" -H "Authorization: Bearer $TOKEN"
      
      echo "Giving CML backend 15 seconds to clear disk configurations..."
      sleep 30
    EOT

    # Safely reference the stored attributes from 'self.triggers'
    environment = {
      CML_ADDRESS = self.triggers.address
      CML_USER    = self.triggers.username
      CML_PWD     = self.triggers.password
      LAB_ID      = self.triggers.lab_id
    }
  }
}
*/

# 5. Output Useful Lab Metrics
output "lab_id" {
  value       = cml2_lifecycle.imported_lab.lab_id
  description = "The unique ID generated for this lab instance"
}

output "node_ip_addresses" {
  value       = cml2_lifecycle.imported_lab.nodes
  description = "Map of nodes and their dynamically assigned IP addresses"
}

