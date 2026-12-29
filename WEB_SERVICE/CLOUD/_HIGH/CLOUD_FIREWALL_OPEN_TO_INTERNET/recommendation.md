**Accept only the addresses that need the service, such as the address range of your office or of your VPN.** A public website can keep its open rules for the ports 80 and 443. The examples use `203.0.113.0/24`, a range that is reserved for documentation. Replace it with the address range of your VPN:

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
	    source_ips = ["203.0.113.0/24"]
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
	    source_addresses = ["203.0.113.0/24"]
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
	    source   = "203.0.113.0/24"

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
	  remote_ip_prefix  = "203.0.113.0/24"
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
	    ipv4     = ["203.0.113.0/24"]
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
	  cidr_ip           = "203.0.113.0/24"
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
	    v4_cidr_blocks = ["203.0.113.0/24"]
	  }
	}
	```

A service that only your own servers use, such as a database, must not accept any address of the internet. Allow only these servers:

- **Hetzner Cloud**: connect the servers with a private network, and remove the rule. The firewall does not filter private networks, so the servers still reach the database.
- **DigitalOcean**: name the servers in `source_droplet_ids` or `source_tags`, and remove `source_addresses`.
- **Oracle Cloud**: put the database in a network security group. In the rule of this group, set `source_type = "NETWORK_SECURITY_GROUP"`, and give the group of the application in `source`.
- **OpenStack**: give the group of the application in `remote_group_id`, and remove `remote_ip_prefix`.
- **Linode**: a rule only accepts address ranges, so give the range of your VPC in `ipv4`.
- **Alibaba Cloud**: give the group of the application in `source_security_group_id`, set `nic_type = "intranet"`, and remove `cidr_ip`.
- **Yandex Cloud**: give the group of the application in `security_group_id`, and remove `v4_cidr_blocks`. For the health checks of a load balancer, set only `predefined_target`.

Open only the ports that the service needs. These settings open every port:

- **Hetzner Cloud**: `port = "any"` or `port = "1-65535"`.
- **DigitalOcean**: `port_range = "all"` or `port_range = "1-65535"`.
- **Oracle Cloud**: `protocol = "all"`, or a rule for TCP without `tcp_options`.
- **OpenStack**: a rule without `port_range_min` and `port_range_max`.
- **Linode**: a rule without `ports`. With `protocol = "ALL"`, the rule is also for every protocol.
- **Alibaba Cloud**: `ip_protocol = "all"` or `port_range = "1/65535"`.
- **Yandex Cloud**: a rule without `port`, `from_port` and `to_port`. With `protocol = "ANY"`, the rule is also for every protocol.

Check these points of each firewall:

- On Linode, set `inbound_policy = "DROP"`, and add one rule with the action `ACCEPT` for each public service.
- Give a public address only to the servers that need one. In Oracle Cloud, the servers of a subnet with `prohibit_public_ip_on_vnic = true` cannot have one.
- Check the IPv6 rules as well. A rule for `::/0` opens the port in the same way.
- If SSH or a database was open, look for logins and accounts that you do not recognize, and replace the passwords and keys of the service.
