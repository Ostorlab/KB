First decide if the service is made for the public. If it is not, give the role only to the applications that call it, and refuse the requests that come from the internet:

=== "Terraform"

	```hcl
	resource "google_cloud_run_v2_service" "invoices" {
	  name     = "invoices"
	  location = "europe-west1"
	  ingress  = "INGRESS_TRAFFIC_INTERNAL_ONLY"

	  template {
	    containers {
	      image = "europe-west1-docker.pkg.dev/example/shop/invoices:1.4.0"
	    }
	  }
	}

	resource "google_cloud_run_v2_service_iam_member" "shop" {
	  name     = google_cloud_run_v2_service.invoices.name
	  location = google_cloud_run_v2_service.invoices.location
	  role     = "roles/run.invoker"
	  member   = google_service_account.shop.member
	}
	```

If the service is made for the public:

- Check in the code the identity and the permissions of the user for each operation that is not public.
- Set a maximum number of instances with `max_instance_count`, in the `scaling` block of the service, to limit the cost of an attack.
- Give the service its own service account, with only the permissions it needs, so that a vulnerability in the code has a limited effect.
