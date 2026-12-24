Memorystore creates Redis and Valkey stores with a private address. By default, these stores **do not ask for a password**. Any machine or container of the network, or of a network connected to it, can use them.

A store often contains sessions, tokens and personal data. An attacker who controls one machine of the network can:

- Read the sessions of the users, and act in their place.
- Change the data, and so what the applications show or decide.
- Delete everything with one command.

The following stores do not ask for a password:

=== "Terraform"

	```hcl
	resource "google_redis_instance" "sessions" {
	  name           = "sessions"
	  region         = "europe-west1"
	  memory_size_gb = 1
	}

	resource "google_redis_cluster" "carts" {
	  name               = "carts"
	  region             = "europe-west1"
	  shard_count        = 3
	  authorization_mode = "AUTH_MODE_DISABLED"

	  psc_configs {
	    network = google_compute_network.main.id
	  }
	}
	```
