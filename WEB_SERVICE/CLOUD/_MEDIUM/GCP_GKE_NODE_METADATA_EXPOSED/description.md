Each node of a GKE cluster is a virtual machine. Its **metadata server** gives information to the machine at the address `169.254.169.254`, such as the access tokens of its service account and the credentials that the node uses to join the cluster.

With the mode `GCE_METADATA`, this server also answers to the containers. Any container can then ask for the credentials of the node, without any permission in Kubernetes. An attacker who controls one container, or who can make an application request an address of their choice, can:

- Use the service account of the node in Google Cloud. By default, this account can often do much more than one application needs.
- Use the identity of the node in Kubernetes, to read information about the other applications.

The following nodes give their credentials to the containers:

=== "Terraform"

	```hcl
	resource "google_container_node_pool" "shop" {
	  name       = "shop"
	  cluster    = google_container_cluster.shop.id
	  node_count = 2

	  node_config {
	    machine_type = "e2-standard-2"

	    workload_metadata_config {
	      mode = "GCE_METADATA"
	    }
	  }
	}
	```
