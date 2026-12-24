Create a service account for each kind of machine, and give it only the roles it needs. The scope `cloud-platform` is then correct, because the roles set the limit:

=== "Terraform"

	```hcl
	resource "google_service_account" "worker" {
	  account_id = "worker"
	}

	resource "google_storage_bucket_iam_member" "worker" {
	  bucket = google_storage_bucket.jobs.name
	  role   = "roles/storage.objectViewer"
	  member = google_service_account.worker.member
	}

	resource "google_compute_instance" "worker" {
	  name         = "worker"
	  machine_type = "e2-medium"
	  zone         = "europe-west1-b"

	  boot_disk {
	    initialize_params {
	      image = "debian-cloud/debian-12"
	    }
	  }

	  network_interface {
	    subnetwork = google_compute_subnetwork.private.name
	  }

	  service_account {
	    email  = google_service_account.worker.email
	    scopes = ["cloud-platform"]
	  }
	}
	```

- For a GKE node pool, set `service_account` in `node_config`, and give the account the role `roles/container.defaultNodeServiceAccount`.
- If a machine does not use the Google Cloud APIs, create it without the `service_account` block.
- Remove the `Editor` role from the default account when no machine depends on it, and use the organization policy `constraints/iam.automaticIamGrantsForDefaultServiceAccounts` so that new projects do not receive it.
