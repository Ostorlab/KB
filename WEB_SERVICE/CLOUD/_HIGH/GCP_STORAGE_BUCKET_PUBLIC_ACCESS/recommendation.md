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
- To publish a website, use a separate bucket that contains nothing else, without public access prevention. Give `allUsers` the role `roles/storage.legacyObjectReader` on this bucket. It reads the files, but it does not list them, unlike `roles/storage.objectViewer`.
- If the bucket was public, check its access logs, and replace the secrets that the files contain.
