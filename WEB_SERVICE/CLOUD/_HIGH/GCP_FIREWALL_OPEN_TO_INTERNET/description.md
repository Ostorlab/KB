A firewall rule of a VPC network decides which connections can reach the virtual machines. The ranges `0.0.0.0/0` (IPv4) and `::/0` (IPv6) mean **every address on the internet**. The rules of a firewall policy work in the same way, on all the networks and projects that use the policy.

This is expected for a public website on port 443. It is dangerous for the services that administrators and applications use internally, such as SSH (22), Remote Desktop (3389), or databases like PostgreSQL (5432), MySQL (3306) and Redis (6379). It is worse when the rule opens all the ports. A rule without `target_tags` or `target_service_accounts` applies to all the machines of the network.

Automated tools scan the whole internet for these ports all the time. When a machine has an external address, attackers can try passwords and stolen keys, and exploit a vulnerability of the service as soon as it is published.

The following rule opens SSH to the whole internet:

=== "Terraform"

	```hcl
	resource "google_compute_firewall" "ssh" {
	  name          = "ssh"
	  network       = google_compute_network.main.name
	  source_ranges = ["0.0.0.0/0"]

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
	        name: ssh
	        network:
	          selfLink: global/networks/main
	        source_ranges: ["0.0.0.0/0"]
	        allowed:
	          - ip_protocol: tcp
	            ports: ["22"]
	        project: example-shop
	        auth_kind: application
	        state: present
	```
