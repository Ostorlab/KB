Kubernetes normally uses role-based access control (RBAC): an identity can only do what a role allows. GKE also has an older system, the **legacy authorization** (ABAC). When it is on, GKE gives fixed and broad permissions to the identities of the cluster, the service accounts included, whatever the roles say.

Every container receives the token of a service account by default. So, when an attacker takes control of one container, for example through a vulnerability of a website, they can use this token to:

- Read all the secrets of the cluster.
- Start containers of their own, with access to the nodes.
- Change or delete the other applications.

The legacy authorization is off by default. The following cluster turns it on:

=== "Terraform"

	```hcl
	resource "google_container_cluster" "shop" {
	  name               = "shop"
	  location           = "europe-west1"
	  initial_node_count = 1
	  enable_legacy_abac = true
	}
	```
