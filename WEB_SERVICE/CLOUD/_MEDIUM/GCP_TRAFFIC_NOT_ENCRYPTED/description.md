TLS encrypts the connection between a client and a database, and proves the identity of the database. **Cloud SQL** accepts the connections with and without TLS, unless the configuration requires it. **AlloyDB** requires TLS by default, but the configuration can turn this off.

Google encrypts the traffic between the private addresses of its network by itself. It does not do it for a public address. A client outside of Google Cloud, such as a tool in your office or an application at another provider, can then connect without encryption, and nobody notices, because everything works.

An attacker who can read this traffic gets the queries and the data of the database. An attacker who can change it can also modify the answers.

The following instance accepts unencrypted connections from an office:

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
	        name  = "office"
	        value = "203.0.113.0/24"
	      }
	    }
	  }
	}
	```
