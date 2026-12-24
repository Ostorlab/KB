Turn off the addresses of the control plane, and use its DNS endpoint. With `allow_external_traffic = true`, this endpoint can be reached from any network, but Google Cloud checks the identity and the IAM permissions of each caller before the request reaches the cluster:

=== "Terraform"

	```hcl
	resource "google_container_cluster" "shop" {
	  name               = "shop"
	  location           = "europe-west1"
	  initial_node_count = 1

	  control_plane_endpoints_config {
	    dns_endpoint_config {
	      allow_external_traffic = true
	    }

	    ip_endpoints_config {
	      enabled = false
	    }
	  }
	}
	```

When the public address is needed, authorize only known networks, such as the ones of your office, your VPN or your deployment tools:

=== "Terraform"

	```hcl
	resource "google_container_cluster" "shop" {
	  name               = "shop"
	  location           = "europe-west1"
	  initial_node_count = 1

	  master_authorized_networks_config {
	    cidr_blocks {
	      display_name = "company VPN"
	      cidr_block   = "203.0.113.0/24"
	    }
	  }
	}
	```

- To also limit the networks that can use the DNS endpoint, add the cluster to a perimeter of VPC Service Controls.
- Before the change, check that your deployment pipeline can still reach the cluster.
- Set these options explicitly. Without them, the version of the cluster decides if the public address exists.
