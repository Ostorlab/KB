Accept only the tokens of your organization with an attribute condition, and give the permission to one repository. Use the numbers that GitHub gives to them, because a name can be taken by someone else after a deletion:

=== "Terraform"

	```hcl
	resource "google_iam_workload_identity_pool_provider" "github" {
	  workload_identity_pool_id          = google_iam_workload_identity_pool.github.workload_identity_pool_id
	  workload_identity_pool_provider_id = "github"
	  attribute_condition                = "assertion.repository_owner_id == '12345678'"

	  attribute_mapping = {
	    "google.subject"          = "assertion.sub"
	    "attribute.repository_id" = "assertion.repository_id"
	  }

	  oidc {
	    issuer_uri = "https://token.actions.githubusercontent.com"
	  }
	}

	resource "google_service_account_iam_member" "deployment" {
	  service_account_id = google_service_account.deployment.name
	  role               = "roles/iam.workloadIdentityUser"
	  member             = "principalSet://iam.googleapis.com/${google_iam_workload_identity_pool.github.name}/attribute.repository_id/987654321"
	}
	```

- To accept only one branch, add it to the condition, such as `assertion.ref == 'refs/heads/main'`.
- For GitLab, use `assertion.namespace_id` for your group, and `assertion.project_id` for one project.
- Give the service account only the permissions that the pipeline needs.
- Look in the audit logs for the exchanges of tokens on this pool with a subject that is not yours. If you find some, remove the permission and review what they did.
