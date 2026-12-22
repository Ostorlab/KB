Turn on the authentication. Redis sends the password in each new connection, so turn on the encryption at the same time:

=== "Terraform"

	```hcl
	resource "google_redis_instance" "sessions" {
	  name                    = "sessions"
	  region                  = "europe-west1"
	  memory_size_gb          = 1
	  auth_enabled            = true
	  transit_encryption_mode = "SERVER_AUTHENTICATION"
	}
	```

A cluster checks the identity of the application with IAM, so there is no password to store:

=== "Terraform"

	```hcl
	resource "google_redis_cluster" "carts" {
	  name                    = "carts"
	  region                  = "europe-west1"
	  shard_count             = 3
	  authorization_mode      = "AUTH_MODE_IAM_AUTH"
	  transit_encryption_mode = "TRANSIT_ENCRYPTION_MODE_SERVER_AUTHENTICATION"

	  psc_configs {
	    network = google_compute_network.main.id
	  }
	}

	resource "google_project_iam_member" "shop" {
	  project = "example-shop"
	  role    = "roles/redis.dbConnectionUser"
	  member  = google_service_account.shop.member
	}
	```

- Update the applications before the change: a client without a password is refused as soon as the authentication is on.
- Read the plan of Terraform before you apply it. If the plan replaces the store, the data in it is deleted.
- Keep the password in Secret Manager, not in the code of the application.
