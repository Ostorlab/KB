Some roles do not look dangerous, but they lead to all the others:

- `roles/iam.serviceAccountTokenCreator` and `roles/iam.serviceAccountKeyAdmin` create credentials for service accounts.
- `roles/iam.serviceAccountUser` attaches a service account to a machine or a function. Whoever can also create one of them then uses the rights of this account.
- `roles/resourcemanager.projectIamAdmin` and `roles/iam.securityAdmin` change the permissions of the project.

When one of these roles is given **on a whole project**, on a folder or on an organization, it applies to all the service accounts in it, the most powerful ones included. A custom role with one of the same permissions, such as `iam.serviceAccounts.getAccessToken`, has the same effect.

A service account is the identity of an application, a virtual machine or a deployment pipeline. An attacker who takes control of it acts as the most powerful account, or gives itself the role `roles/owner`. They then control the whole project.

The following service account can act as every other one:

=== "Terraform"

	```hcl
	resource "google_service_account" "scheduler" {
	  account_id = "scheduler"
	}

	resource "google_project_iam_member" "scheduler" {
	  project = "example-shop"
	  role    = "roles/iam.serviceAccountTokenCreator"
	  member  = google_service_account.scheduler.member
	}
	```
