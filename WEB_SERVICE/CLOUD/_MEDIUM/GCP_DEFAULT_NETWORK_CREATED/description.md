Google Cloud creates a network with the name `default` in each new project, unless the configuration refuses it. This network already has firewall rules:

- SSH (port 22) and Remote Desktop (port 3389) are open to `0.0.0.0/0`, so to **the whole internet**.
- All the ports are open between the machines of the network.

A machine that is created without a network joins this one. When it has a public address, its SSH or RDP port is open to the internet, although nobody decided it. Automatic tools scan the internet for these ports all the time, and try passwords and stolen keys on each machine they find.

The following project gets the default network:

=== "Terraform"

	```hcl
	resource "google_project" "shop" {
	  name            = "shop"
	  project_id      = "example-shop"
	  folder_id       = google_folder.production.id
	  billing_account = var.billing_account
	}
	```
