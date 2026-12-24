A pipeline of GitHub Actions or GitLab can use Google Cloud without a stored key. GitHub or GitLab signs a token for each run, and a **workload identity pool** of Google Cloud accepts these tokens. Every repository of GitHub receives its tokens from the same address, including the repositories of people you do not know. Two settings tell your repository from the others:

- The **attribute condition** of the pool provider refuses the tokens of the other repositories.
- The **member** of the permission names one repository, such as `principalSet://.../attribute.repository/example-org/shop`.

Here, both are missing. The pool provider has no condition, and the permission is given to all the identities of the pool, with a member that ends with `/*`. An attacker creates a free account, runs a pipeline in their own repository, and gets the permission. They need only the number of the project, the names of the pool and of its provider, and the email address of the service account. These are often visible in public workflow files and logs.

A pipeline usually deploys code or infrastructure, so the attacker often gets wide permissions on the project.

The following configuration lets any GitHub repository use the service account:

=== "Terraform"

	```hcl
	resource "google_iam_workload_identity_pool" "github" {
	  workload_identity_pool_id = "github"
	}

	resource "google_iam_workload_identity_pool_provider" "github" {
	  workload_identity_pool_id          = google_iam_workload_identity_pool.github.workload_identity_pool_id
	  workload_identity_pool_provider_id = "github"

	  attribute_mapping = {
	    "google.subject" = "assertion.sub"
	  }

	  oidc {
	    issuer_uri = "https://token.actions.githubusercontent.com"
	  }
	}

	resource "google_service_account_iam_member" "deployment" {
	  service_account_id = google_service_account.deployment.name
	  role               = "roles/iam.workloadIdentityUser"
	  member             = "principalSet://iam.googleapis.com/${google_iam_workload_identity_pool.github.name}/*"
	}
	```
