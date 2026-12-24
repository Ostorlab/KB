Give a password to the user. With `password_wo`, Terraform sends the password to Cloud SQL without writing it in its state:

=== "Terraform"

	```hcl
	ephemeral "random_password" "shop" {
	  length = 32
	}

	resource "google_sql_user" "shop" {
	  name                = "shop"
	  instance            = google_sql_database_instance.shop.name
	  password_wo         = ephemeral.random_password.shop.result
	  password_wo_version = 1
	}
	```

A service account can also log in with its Google identity, without any password:

=== "Terraform"

	```hcl
	resource "google_sql_user" "application" {
	  name     = google_service_account.shop.email
	  instance = google_sql_database_instance.shop.name
	  type     = "CLOUD_IAM_SERVICE_ACCOUNT"
	}
	```

- The login with a Google identity needs the flag `cloudsql_iam_authentication` on the instance.
- Delete the user `root` when nobody needs it, or give it a long random password.
- Turn on the password policy of the instance, so that MySQL refuses users without a strong password.
- Look at the connections of this user in the logs of the instance.
