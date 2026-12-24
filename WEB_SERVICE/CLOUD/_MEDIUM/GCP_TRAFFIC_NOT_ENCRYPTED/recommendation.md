Require TLS for all the connections:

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
	      ssl_mode     = "ENCRYPTED_ONLY"

	      authorized_networks {
	        name  = "office"
	        value = "203.0.113.0/24"
	      }
	    }
	  }
	}
	```

- The Cloud SQL Auth Proxy is often a better solution. It encrypts the connection, checks the identity of the caller with IAM, and needs no authorized network.
- If only applications in Google Cloud use the database, give it a private address only.
- Make the clients check the certificate of the server, for example with `sslmode=verify-ca` for PostgreSQL. Without this check, an attacker can take the place of the server.
- Before the change, update the clients that still connect without encryption. The database refuses them afterwards.
