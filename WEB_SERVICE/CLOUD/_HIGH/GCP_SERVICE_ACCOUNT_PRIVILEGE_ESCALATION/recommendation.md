Give the role on the one service account that is needed, and not on the project:

=== "Terraform"

	```hcl
	resource "google_service_account_iam_member" "scheduler" {
	  service_account_id = google_service_account.reports.name
	  role               = "roles/iam.serviceAccountTokenCreator"
	  member             = google_service_account.scheduler.member
	}
	```

A pipeline that must give roles to other accounts can receive a condition, which limits the roles that it can give:

=== "Terraform"

	```hcl
	resource "google_project_iam_member" "deployment" {
	  project = "example-shop"
	  role    = "roles/resourcemanager.projectIamAdmin"
	  member  = google_service_account.deployment.member

	  condition {
	    title      = "only_storage_viewer"
	    expression = "api.getAttribute('iam.googleapis.com/modifiedGrantsByRole', []).hasOnly(['roles/storage.objectViewer'])"
	  }
	}
	```

- Check why the application needs the role. An application that only uses its own identity needs none of them.
- Use one service account for each application, so that the control of one of them does not give the rights of the others.
- Look in the audit logs for the calls to `GenerateAccessToken` and `SetIamPolicy` made by this account.
