Give the instance only a private address, and connect your applications through your VPC network:

=== "Terraform"

	```hcl
	resource "google_sql_database_instance" "shop" {
	  name             = "shop"
	  database_version = "POSTGRES_17"
	  region           = "europe-west1"

	  settings {
	    tier = "db-custom-2-7680"

	    ip_configuration {
	      ipv4_enabled    = false
	      private_network = google_compute_network.main.id
	      ssl_mode        = "ENCRYPTED_ONLY"
	    }
	  }

	  depends_on = [google_service_networking_connection.databases]
	}
	```

When the public address is needed, remove `0.0.0.0/0` from the list. The Cloud SQL Auth Proxy then connects without any authorized network: it checks the identity of the caller with IAM, and encrypts the connection.

- If a tool cannot use the proxy, authorize only its address.
- If the instance was open, check its logs for connections from unknown addresses, and change its passwords.
