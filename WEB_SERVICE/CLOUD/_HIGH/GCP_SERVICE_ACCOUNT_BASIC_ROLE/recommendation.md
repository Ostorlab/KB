Give the predefined roles that match what the application does, on the smallest resource. The following pipeline can deploy one Cloud Run service, and nothing else:

=== "Terraform"

	```hcl
	resource "google_cloud_run_v2_service_iam_member" "deployment" {
	  name     = google_cloud_run_v2_service.shop.name
	  location = google_cloud_run_v2_service.shop.location
	  role     = "roles/run.developer"
	  member   = google_service_account.deployment.member
	}

	resource "google_service_account_iam_member" "deployment" {
	  service_account_id = google_service_account.shop.name
	  role               = "roles/iam.serviceAccountUser"
	  member             = google_service_account.deployment.member
	}
	```

- For an account that already exists, use the IAM recommender. It looks at the permissions used in the last 90 days, and proposes a smaller role.
- Do not create keys for service accounts. For a pipeline outside Google Cloud, use Workload Identity Federation.
- Give each application its own service account, so that their permissions stay separate.
