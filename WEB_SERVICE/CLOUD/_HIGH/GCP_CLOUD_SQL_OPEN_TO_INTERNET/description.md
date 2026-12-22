A Cloud SQL instance with a public address refuses every direct connection, except from the **authorized networks**. When this list contains `0.0.0.0/0`, the instance accepts connections from every address on the internet. An AlloyDB instance with a public address works in the same way, with its list of authorized external networks.

An attacker who finds the address can then:

- Try passwords, or credentials stolen elsewhere, without any limit from the network.
- Use a password that was leaked in source code or in a log, from anywhere.
- Exploit a vulnerability of the database before it is corrected.

This entry is often added to make a first test work, and stays afterwards.

The following instance is open to the internet:

=== "Terraform"

	```hcl
	resource "google_sql_database_instance" "shop" {
	  name             = "shop"
	  database_version = "POSTGRES_17"
	  region           = "europe-west1"

	  settings {
	    tier = "db-custom-2-7680"

	    ip_configuration {
	      ipv4_enabled = true

	      authorized_networks {
	        name  = "everyone"
	        value = "0.0.0.0/0"
	      }
	    }
	  }
	}
	```
