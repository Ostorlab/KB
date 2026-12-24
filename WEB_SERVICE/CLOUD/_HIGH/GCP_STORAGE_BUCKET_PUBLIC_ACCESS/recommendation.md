Give the role to the identities that need it. Turn on uniform bucket-level access, which turns off the ACLs, and public access prevention, which refuses any permission for everyone:

=== "Terraform"

	```hcl
	resource "google_storage_bucket" "exports" {
	  name                        = "example-exports"
	  location                    = "EU"
	  uniform_bucket_level_access = true
	  public_access_prevention    = "enforced"
	}

	resource "google_storage_bucket_iam_member" "reports" {
	  bucket = google_storage_bucket.exports.name
	  role   = "roles/storage.objectViewer"
	  member = google_service_account.reports.member
	}
	```

=== "Ansible"

	```yaml
	- hosts: localhost
	  tasks:
	    - google.cloud.gcp_storage_bucket:
	        name: example-exports
	        location: EU
	        iam_configuration:
	          uniform_bucket_level_access:
	            enabled: true
	          public_access_prevention: enforced
	        project: example-shop
	        auth_kind: application
	        state: present
	```

Ansible has no module that gives a role on a bucket. The Ansible example closes the public access, and `gcloud storage buckets add-iam-policy-binding` then gives the role to the identities that need it.

- To protect all the buckets of an organization, use the organization policy `constraints/storage.publicAccessPrevention`.
- To share one file with someone outside, create a signed URL with a short lifetime.
- To publish a website, use a separate bucket that contains nothing else, without public access prevention. Give `allUsers` the role `roles/storage.legacyObjectReader` on this bucket. It reads the files, but it does not list them, unlike `roles/storage.objectViewer`.
- If the bucket was public, check its access logs, and replace the secrets that the files contain.
