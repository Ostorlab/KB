A Cloud Storage bucket becomes **public** when a permission is given to one of two special members:

- `allUsers`: anyone on the internet, without an account.
- `allAuthenticatedUsers`: anyone with a Google account. Creating an account is free, so this is almost the same as everyone.

The permission can come from an IAM role, or from an access control list (ACL) such as `publicRead`. Depending on it, an attacker can:

- Read the files of the bucket, such as backups, logs, exports or documents of customers.
- List the files, which makes it easy to find the interesting ones.
- Upload or replace files. If the bucket serves the scripts of a website, the attacker can then run code in the browser of its visitors.

The following configuration lets anyone list and read the files of a bucket:

=== "Terraform"

	```hcl
	resource "google_storage_bucket" "exports" {
	  name     = "example-exports"
	  location = "EU"
	}

	resource "google_storage_bucket_iam_member" "everyone" {
	  bucket = google_storage_bucket.exports.name
	  role   = "roles/storage.objectViewer"
	  member = "allUsers"
	}
	```

=== "Ansible"

	```yaml
	- hosts: localhost
	  tasks:
	    - google.cloud.gcp_storage_bucket:
	        name: example-exports
	        location: EU
	        default_object_acl:
	          - bucket:
	              name: example-exports
	            entity: allUsers
	            role: READER
	        project: example-shop
	        auth_kind: application
	        state: present

	    - google.cloud.gcp_storage_bucket_access_control:
	        bucket:
	          name: example-exports
	        entity: allUsers
	        role: READER
	        project: example-shop
	        auth_kind: application
	        state: present
	```
