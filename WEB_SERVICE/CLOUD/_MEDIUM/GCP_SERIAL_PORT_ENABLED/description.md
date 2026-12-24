The serial console gives a terminal on a virtual machine through the servers of Google. It is useful to repair a machine whose network does not work.

When the metadata `serial-port-enable` is on, Google accepts connections to this console from **any address on the internet**. The firewall of your network does not apply, because the connection does not go through it. A machine without a public address can also be reached in this way.

An SSH key is then the only protection. An attacker who finds a key of the project, for example on a laptop or in a repository, connects to the machine, although the firewall closes the SSH port.

The following machine accepts these connections:

=== "Terraform"

	```hcl
	resource "google_compute_instance" "shop" {
	  name         = "shop"
	  machine_type = "e2-medium"
	  zone         = "europe-west1-b"

	  boot_disk {
	    initialize_params {
	      image = "debian-cloud/debian-13"
	    }
	  }

	  network_interface {
	    subnetwork = google_compute_subnetwork.main.id
	  }

	  metadata = {
	    serial-port-enable = "TRUE"
	  }
	}
	```
