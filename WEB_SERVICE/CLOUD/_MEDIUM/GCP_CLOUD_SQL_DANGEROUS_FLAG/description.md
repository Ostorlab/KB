The database flags of Cloud SQL change the options of the database engine. Four of them, which are off by default, give more power to the users of a database:

- `external scripts enabled` (SQL Server): a query can run R and Python code on the server.
- `contained database authentication` (SQL Server): the owner of one database can create accounts that log in to the server, without its administrator.
- `cross db ownership chaining` (SQL Server): the users of one database can reach objects of the other databases with the same owner.
- `local_infile` (MySQL): a query can load files of the machine that sends it, which is the server of the application.

An attacker who can send a query, for example with a SQL injection or a stolen password, uses these options to go further than the data of one application. They run code, read the other databases, keep an access to the server, or read the configuration files of the application.

The following instances turn on two of these options:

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
	      value = "on"
	    }
	  }
	}

	resource "google_sql_database_instance" "shop" {
	  name             = "shop"
	  database_version = "MYSQL_8_4"
	  region           = "europe-west1"

	  settings {
	    tier = "db-custom-2-7680"

	    database_flags {
	      name  = "local_infile"
	      value = "on"
	    }
	  }
	}
	```
