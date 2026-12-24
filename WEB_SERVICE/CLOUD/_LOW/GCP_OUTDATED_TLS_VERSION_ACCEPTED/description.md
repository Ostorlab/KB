An SSL policy decides which versions of TLS a load balancer accepts. When the policy does not give a minimum version, Google Cloud uses **TLS 1.0**.

TLS 1.0 and TLS 1.1 were published in 1999 and 2006. They use old algorithms, such as MD5 and SHA-1, and several attacks on them are known. The IETF, which writes the internet standards, deprecated both versions in 2021 (RFC 8996), and current browsers refuse them.

An attacker between a client and the load balancer can make an old client use the weak version, and then attack the encryption. This is difficult in practice, so the risk is low. But no current client needs these versions, and many security standards forbid them.

The following policy accepts TLS 1.0:

=== "Terraform"

	```hcl
	resource "google_compute_ssl_policy" "shop" {
	  name    = "shop"
	  profile = "MODERN"
	}
	```
