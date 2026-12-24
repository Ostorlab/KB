A network security group filters the traffic of Azure subnets and virtual machines. In a rule, the sources `*`, `Internet` and `0.0.0.0/0` include **every address on the internet**.

This is expected for a public website on port 443. It is dangerous for the services that administrators and applications use internally, such as SSH (22), Remote Desktop (3389), or databases like SQL Server (1433), PostgreSQL (5432) and Redis (6379). It is worse when the rule opens all the ports.

Automated tools scan the whole internet for these ports all the time. When the machine has a public address, attackers can try passwords and stolen credentials, and exploit a vulnerability of the service as soon as it is published. When it has no public address, the rule leaves the machine exposed as soon as the network changes.

The following rule opens Remote Desktop to the whole internet:

=== "Terraform"

	```hcl
	resource "azurerm_network_security_rule" "remote_desktop" {
	  name                        = "remote-desktop"
	  resource_group_name         = azurerm_resource_group.shop.name
	  network_security_group_name = azurerm_network_security_group.servers.name
	  priority                    = 200
	  direction                   = "Inbound"
	  access                      = "Allow"
	  protocol                    = "Tcp"
	  source_address_prefix       = "*"
	  source_port_range           = "*"
	  destination_address_prefix  = "*"
	  destination_port_range      = "3389"
	}
	```

=== "Bicep"

	```bicep
	resource servers 'Microsoft.Network/networkSecurityGroups@2024-05-01' = {
	  name: 'servers'
	  location: location
	  properties: {
	    securityRules: [
	      {
	        name: 'remote-desktop'
	        properties: {
	          access: 'Allow'
	          direction: 'Inbound'
	          priority: 200
	          protocol: 'Tcp'
	          sourceAddressPrefix: '*'
	          sourcePortRange: '*'
	          destinationAddressPrefix: '*'
	          destinationPortRange: '3389'
	        }
	      }
	    ]
	  }
	}
	```

=== "Ansible"

	```yaml
	- hosts: localhost
	  tasks:
	    - azure.azcollection.azure_rm_securitygroup:
	        resource_group: shop
	        name: servers
	        rules:
	          - name: remote-desktop
	            priority: 200
	            direction: Inbound
	            access: Allow
	            protocol: Tcp
	            source_address_prefix: "*"
	            destination_address_prefix: "*"
	            destination_port_range: 3389
	```
