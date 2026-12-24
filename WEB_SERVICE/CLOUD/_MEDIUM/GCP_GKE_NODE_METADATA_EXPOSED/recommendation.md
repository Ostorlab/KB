Use the GKE metadata server. It hides the credentials of the node, and gives to each application the identity of its own service account. The cluster needs a workload pool:

=== "Terraform"

	```hcl
	resource "google_container_cluster" "shop" {
	  name               = "shop"
	  location           = "europe-west1"
	  initial_node_count = 1

	  workload_identity_config {
	    workload_pool = "example-shop.svc.id.goog"
	  }
	}

	resource "google_container_node_pool" "shop" {
	  name       = "shop"
	  cluster    = google_container_cluster.shop.id
	  node_count = 2

	  node_config {
	    machine_type    = "e2-standard-2"
	    service_account = google_service_account.nodes.email

	    workload_metadata_config {
	      mode = "GKE_METADATA"
	    }
	  }
	}
	```

- Before the change, give a Google service account to the applications that use the one of the nodes today. They lose this access.
- Give the nodes their own service account, with the role `roles/container.defaultNodeServiceAccount` only.
- The Autopilot clusters always use the GKE metadata server.
