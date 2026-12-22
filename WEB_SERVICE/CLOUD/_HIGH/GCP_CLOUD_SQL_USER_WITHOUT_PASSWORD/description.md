Cloud SQL can create a MySQL user without a password. MySQL then accepts the login with **the name of the user only**.

The network of the instance is the only protection left. Any machine of the VPC network, and any machine of an authorized network, can log in as this user. The names of the users are easy to guess: `root`, `admin`, or the name of the application.

An attacker who controls one machine of the network then reads and changes the data of the database. The user `root` has almost all the rights on the instance.

The following user has no password:

=== "Terraform"

	```hcl
	resource "google_sql_database_instance" "shop" {
	  name             = "shop"
	  database_version = "MYSQL_8_4"
	  region           = "europe-west1"

	  settings {
	    tier = "db-custom-2-7680"
	  }
	}

	resource "google_sql_user" "root" {
	  name     = "root"
	  host     = "%"
	  instance = google_sql_database_instance.shop.name
	}
	```
