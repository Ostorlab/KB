Serve the application with an HTTPS proxy, and use a second URL map for plain HTTP that only redirects:

=== "Terraform"

	```hcl
	resource "google_compute_target_https_proxy" "shop" {
	  name             = "shop"
	  url_map          = google_compute_url_map.shop.id
	  ssl_certificates = [google_compute_managed_ssl_certificate.shop.id]
	}

	resource "google_compute_global_forwarding_rule" "https" {
	  name                  = "shop-https"
	  load_balancing_scheme = "EXTERNAL_MANAGED"
	  ip_address            = google_compute_global_address.shop.id
	  target                = google_compute_target_https_proxy.shop.id
	  port_range            = "443"
	}

	resource "google_compute_url_map" "redirect" {
	  name = "redirect"

	  default_url_redirect {
	    https_redirect         = true
	    redirect_response_code = "MOVED_PERMANENTLY_DEFAULT"
	    strip_query            = false
	  }
	}

	resource "google_compute_target_http_proxy" "redirect" {
	  name    = "redirect"
	  url_map = google_compute_url_map.redirect.id
	}

	resource "google_compute_global_forwarding_rule" "http" {
	  name                  = "shop-http"
	  load_balancing_scheme = "EXTERNAL_MANAGED"
	  ip_address            = google_compute_global_address.shop.id
	  target                = google_compute_target_http_proxy.redirect.id
	  port_range            = "80"
	}
	```

- On App Engine and on the functions of the first generation, use the security level `SECURE_ALWAYS`.
- Send the header `Strict-Transport-Security` from the application, so that browsers use HTTPS directly after the first visit.
- Mark the session cookies as `Secure`, so that a browser never sends them in plain HTTP.
