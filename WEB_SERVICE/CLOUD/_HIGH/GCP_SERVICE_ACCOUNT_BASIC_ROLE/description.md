The **basic roles** of Google Cloud existed before the predefined roles, and they contain thousands of permissions, on all the services of the project:

- `roles/owner` allows everything, the management of the permissions included.
- `roles/editor` allows the creation, the change and the deletion of most resources.

A service account is the identity of an application, a virtual machine or a deployment pipeline. When it has one of these roles, an attacker who takes control of the application or who finds a key of the account can read the data of the project, start machines, change the other applications, and delete the resources. If the role is given on a folder or an organization, this is true for all their projects.

The following service account controls the whole project:

=== "Terraform"

	```hcl
	resource "google_service_account" "deployment" {
	  account_id = "deployment"
	}

	resource "google_project_iam_member" "deployment" {
	  project = "example-shop"
	  role    = "roles/owner"
	  member  = google_service_account.deployment.member
	}
	```
