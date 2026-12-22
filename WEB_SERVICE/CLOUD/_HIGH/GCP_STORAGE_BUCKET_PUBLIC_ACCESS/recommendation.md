Give the role to the identities that need it, and turn on public access prevention, which refuses any later permission for everyone:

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
	    - google.cloud.gcp_storage_bucket_access_control:
	        bucket: shop-backups
	        entity: user-auditor@example.com
	        role: READER
	        project: shop
	        auth_kind: serviceaccount
	        state: present
	```

- To protect all the buckets of an organization, use the organization policy `constraints/storage.publicAccessPrevention`.
- To share one file with someone outside, create a signed URL with a short lifetime.
- To publish a website, use a separate bucket that contains nothing else, with a role that only reads the files.
- If the bucket was public, check its access logs, and replace the secrets that the files contain.
