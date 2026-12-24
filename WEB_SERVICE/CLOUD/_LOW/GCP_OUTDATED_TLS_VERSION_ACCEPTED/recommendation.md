Require TLS 1.2 at least, and use the policy on each HTTPS proxy:

=== "Terraform"

	```hcl
	resource "google_compute_ssl_policy" "shop" {
	  name            = "shop"
	  profile         = "MODERN"
	  min_tls_version = "TLS_1_2"
	}

	resource "google_compute_target_https_proxy" "shop" {
	  name             = "shop"
	  url_map          = google_compute_url_map.shop.id
	  ssl_certificates = [google_compute_managed_ssl_certificate.shop.id]
	  ssl_policy       = google_compute_ssl_policy.shop.id
	}
	```

- A load balancer without any policy also accepts TLS 1.0. Check all of them.
- The profile `RESTRICTED` accepts fewer algorithms than `MODERN`. Use it when you control all the clients.
- Before the change, look at the TLS versions in the logs of the load balancer, and update the clients that use an old one.
