The **control plane** of a GKE cluster runs the Kubernetes API, which controls the whole cluster. When it has a public address, the list of authorized networks decides who can connect. With `0.0.0.0/0` in this list, or with a public address and no list, everyone can. The setting `gcp_public_cidrs_access_enabled` accepts all the machines of Google Cloud, including the machines of other customers. An attacker only needs an account to get one.

The API still requires valid credentials, so it does not give access by itself. But the network protection is missing, and an attacker can:

- Use stolen Google credentials or a stolen service account token from anywhere, without entering your network first.
- Exploit a vulnerability of the Kubernetes API server, or a permission granted to anonymous users by mistake.

The following cluster accepts connections from the whole internet:

=== "Terraform"

	```hcl
	resource "google_container_cluster" "shop" {
	  name               = "shop"
	  location           = "europe-west1"
	  initial_node_count = 1

	  master_authorized_networks_config {
	    cidr_blocks {
	      display_name = "everyone"
	      cidr_block   = "0.0.0.0/0"
	    }
	  }
	}
	```
