Create the project without this network, and define a network with the subnets and the rules that you need:

=== "Terraform"

	```hcl
	resource "google_project" "shop" {
	  name                = "shop"
	  project_id          = "example-shop"
	  folder_id           = google_folder.production.id
	  billing_account     = var.billing_account
	  auto_create_network = false
	}

	resource "google_compute_network" "main" {
	  name                    = "main"
	  project                 = google_project.shop.project_id
	  auto_create_subnetworks = false
	}
	```

An organization policy refuses the default network in all the new projects:

=== "Terraform"

	```hcl
	resource "google_org_policy_policy" "default_network" {
	  name   = "organizations/123456789012/policies/compute.skipDefaultNetworkCreation"
	  parent = "organizations/123456789012"

	  spec {
	    rules {
	      enforce = "TRUE"
	    }
	  }
	}
	```

- In an existing project, move the machines to the new network, and then delete the network `default`.
- If you cannot delete it now, delete its rules `default-allow-ssh` and `default-allow-rdp`.
- To administer machines, use the TCP forwarding of Identity-Aware Proxy. The machines then need no public address.
