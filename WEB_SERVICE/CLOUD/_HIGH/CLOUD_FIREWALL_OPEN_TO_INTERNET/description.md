**A firewall rule with the source `0.0.0.0/0` or `::/0` accepts connections from the whole internet.** The first range holds every IPv4 address, and the second one every IPv6 address. The firewalls and security groups of Hetzner Cloud, DigitalOcean, Oracle Cloud, OpenStack, Linode, Alibaba Cloud and Yandex Cloud all read these ranges in the same way.

This is expected for a public website on the ports 80 and 443. It is dangerous for a service that only administrators and applications use, such as SSH (22), Remote Desktop (3389), PostgreSQL (5432), MySQL (3306) or Redis (6379). It is worse when the rule opens every port.

In some clouds, a missing setting opens more than the code shows:

- **Oracle Cloud**: a rule for TCP (`protocol = "6"`) without `tcp_options` opens every TCP port.
- **OpenStack**: a rule without `remote_ip_prefix` and without a remote group accepts every address. A rule without a port range opens every port.
- **Linode**: `inbound_policy = "ACCEPT"` accepts all the connections that no rule drops. A rule without `ports` opens every port.
- **Yandex Cloud**: a rule without `port`, `from_port` and `to_port` opens every port. A `predefined_target` does not limit a rule that also has `v4_cidr_blocks`.

Automated tools scan the whole internet for open ports all the time. When the server has a public address, an attacker can:

- Try passwords and stolen keys on SSH or Remote Desktop, and take control of the server.
- Read, change and delete the data of a database that has no password or a weak one.
- Use a vulnerability of the service as soon as it is published.

The following rules open SSH to the whole internet:

=== "Terraform (Hetzner)"

	```hcl
	resource "hcloud_firewall" "web" {
	  name = "web"

	  apply_to {
	    label_selector = "role=web"
	  }

	  rule {
	    direction  = "in"
	    protocol   = "tcp"
	    port       = "22"
	    source_ips = ["0.0.0.0/0", "::/0"]
	  }
	}
	```

=== "Terraform (DigitalOcean)"

	```hcl
	resource "digitalocean_firewall" "web" {
	  name = "web"
	  tags = ["web"]

	  inbound_rule {
	    protocol         = "tcp"
	    port_range       = "22"
	    source_addresses = ["0.0.0.0/0", "::/0"]
	  }
	}
	```

=== "Terraform (Oracle)"

	```hcl
	resource "oci_core_security_list" "web" {
	  compartment_id = var.compartment_id
	  vcn_id         = oci_core_vcn.main.id
	  display_name   = "web"

	  ingress_security_rules {
	    protocol = "6" # TCP
	    source   = "0.0.0.0/0"

	    tcp_options {
	      min = 22
	      max = 22
	    }
	  }
	}
	```

=== "Terraform (OpenStack)"

	```hcl
	resource "openstack_networking_secgroup_rule_v2" "ssh" {
	  security_group_id = openstack_networking_secgroup_v2.web.id
	  direction         = "ingress"
	  ethertype         = "IPv4"
	  protocol          = "tcp"
	  port_range_min    = 22
	  port_range_max    = 22
	  remote_ip_prefix  = "0.0.0.0/0"
	}
	```

=== "Terraform (Linode)"

	```hcl
	resource "linode_firewall" "web" {
	  label           = "web"
	  linodes         = [linode_instance.web.id]
	  inbound_policy  = "DROP"
	  outbound_policy = "ACCEPT"

	  inbound {
	    label    = "ssh"
	    action   = "ACCEPT"
	    protocol = "TCP"
	    ports    = "22"
	    ipv4     = ["0.0.0.0/0"]
	  }
	}
	```

=== "Terraform (Alibaba)"

	```hcl
	resource "alicloud_security_group_rule" "ssh" {
	  security_group_id = alicloud_security_group.web.id
	  type              = "ingress"
	  ip_protocol       = "tcp"
	  port_range        = "22/22"
	  cidr_ip           = "0.0.0.0/0"
	}
	```

=== "Terraform (Yandex)"

	```hcl
	resource "yandex_vpc_security_group" "web" {
	  name       = "web"
	  network_id = yandex_vpc_network.main.id

	  ingress {
	    protocol       = "TCP"
	    port           = 22
	    v4_cidr_blocks = ["0.0.0.0/0"]
	  }
	}
	```
