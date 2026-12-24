Remove the flags, or turn them off:

=== "Terraform"

	```hcl
	resource "google_sql_database_instance" "reports" {
	  name             = "reports"
	  database_version = "SQLSERVER_2022_STANDARD"
	  region           = "europe-west1"
	  root_password    = random_password.reports.result

	  settings {
	    tier = "db-custom-2-7680"

	    database_flags {
	      name  = "external scripts enabled"
	      value = "off"
	    }
	  }
	}
	```

- Run the scripts that work on the data in another service, such as Cloud Run, with its own permissions.
- If you load files into MySQL from time to time, import them from Cloud Storage. Cloud SQL then reads the file itself, and `local_infile` is not needed.
- Look at the accounts of each contained database before the change, and create a server account for the ones that are still needed.
- Changing some flags restarts the instance. Plan the change.
