Remove the metadata, or turn it off. Use it only during the repair of a machine:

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
	    serial-port-enable = "FALSE"
	    enable-oslogin     = "TRUE"
	  }
	}
	```

- Check the metadata of the project as well. A value there applies to all its machines.
- The organization policy `compute.disableSerialPortAccess` refuses the console on all the machines.
- With OS Login, the access depends on a Google account and its permissions, and not only on a key.
