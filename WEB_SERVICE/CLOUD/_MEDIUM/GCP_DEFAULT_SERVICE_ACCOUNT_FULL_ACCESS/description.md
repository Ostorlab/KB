A virtual machine calls the Google Cloud APIs with a service account. When none is chosen, it uses the **default service account** of Compute Engine, which all the machines of the project share.

In many projects, this account has the `Editor` role, because Google Cloud gave it automatically. Organizations created since May 2024 do not have this behavior by default. The access scopes of the machine normally limit what it can do with the account, but the scope `cloud-platform` removes this limit.

Any program on the machine can ask the metadata server for a token of the account, at `http://metadata.google.internal/computeMetadata/v1/instance/service-accounts/default/token` with the header `Metadata-Flavor: Google`. So an attacker who runs code on the machine receives the permissions of the account. A server-side request forgery (SSRF) in a website on the machine has the same effect, if the attacker can also set this header. With the `Editor` role, this gives control of most of the project.

The following machine uses the default account, because `email` is missing, with full access:

=== "Terraform"

	```hcl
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
	    scopes = ["cloud-platform"]
	  }
	}
	```
