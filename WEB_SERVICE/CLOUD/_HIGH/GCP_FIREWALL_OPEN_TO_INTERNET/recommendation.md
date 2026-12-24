To administer machines, use Identity-Aware Proxy. It checks the identity of each person before the connection, and the machines need no external address. Each person needs the role `roles/iap.tunnelResourceAccessor`, and connects with `gcloud compute ssh --tunnel-through-iap`. The firewall then accepts only the addresses of this service:

=== "Terraform"

	```hcl
	resource "google_compute_firewall" "ssh" {
	  name          = "ssh-from-identity-aware-proxy"
	  network       = google_compute_network.main.name
	  source_ranges = ["35.235.240.0/20"]
	  target_tags   = ["administered"]

	  allow {
	    protocol = "tcp"
	    ports    = ["22"]
	  }
	}
	```

=== "Ansible"

	```yaml
	- hosts: localhost
	  tasks:
	    - google.cloud.gcp_compute_firewall:
	        name: ssh-from-identity-aware-proxy
	        network:
	          selfLink: global/networks/main
	        source_ranges: ["35.235.240.0/20"]
	        target_tags: ["administered"]
	        allowed:
	          - ip_protocol: tcp
	            ports: ["22"]
	        project: example-shop
	        auth_kind: application
	        state: present
	```

For a service used by other machines, such as a database, allow their service account instead of an address range:

=== "Terraform"

	```hcl
	resource "google_compute_firewall" "postgres" {
	  name                    = "postgres"
	  network                 = google_compute_network.main.name
	  source_service_accounts = [google_service_account.application.email]
	  target_service_accounts = [google_service_account.database.email]

	  allow {
	    protocol = "tcp"
	    ports    = ["5432"]
	  }
	}
	```

=== "Ansible"

	```yaml
	- hosts: localhost
	  tasks:
	    - google.cloud.gcp_compute_firewall:
	        name: postgres
	        network:
	          selfLink: global/networks/main
	        source_service_accounts: ["application@example-shop.iam.gserviceaccount.com"]
	        target_service_accounts: ["database@example-shop.iam.gserviceaccount.com"]
	        allowed:
	          - ip_protocol: tcp
	            ports: ["5432"]
	        project: example-shop
	        auth_kind: application
	        state: present
	```

- Create the machines without an external address when they do not serve the public.
- Delete the rules of the network named `default`. Two of them, `default-allow-ssh` and `default-allow-rdp`, open SSH and Remote Desktop to the internet.
