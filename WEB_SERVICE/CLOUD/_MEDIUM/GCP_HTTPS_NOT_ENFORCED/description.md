HTTP sends everything in clear text: the pages, the passwords, the session cookies and the API tokens. HTTPS encrypts the same traffic and proves the identity of the server.

Several Google Cloud services can answer in plain HTTP:

- A **load balancer** with an HTTP proxy serves the application in plain HTTP when its URL map sends the requests to the application, instead of redirecting them.
- An **App Engine** handler, or a function of the first generation, answers over both protocols when its security level is `SECURE_OPTIONAL`.

A user who types an address without `https://`, or who follows an old link, then sends a request in plain HTTP. An attacker between this user and Google Cloud, for example on the same Wi-Fi network, can:

- Read the passwords, the cookies and the personal data of the user.
- Change the page that the user receives, for example to add a false login form.

The following load balancer serves the application in plain HTTP:

=== "Terraform"

	```hcl
	resource "google_compute_url_map" "shop" {
	  name            = "shop"
	  default_service = google_compute_backend_service.shop.id
	}

	resource "google_compute_target_http_proxy" "shop" {
	  name    = "shop"
	  url_map = google_compute_url_map.shop.id
	}

	resource "google_compute_global_forwarding_rule" "http" {
	  name                  = "shop-http"
	  load_balancing_scheme = "EXTERNAL_MANAGED"
	  target                = google_compute_target_http_proxy.shop.id
	  port_range            = "80"
	}
	```
