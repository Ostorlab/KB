Allow only the sources that need the service. For a service used by people, use the address range of your office or your VPN:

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
	  source_address_prefix       = "203.0.113.0/24"
	  source_port_range           = "*"
	  destination_address_prefix  = "10.0.1.0/24"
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
	          sourceAddressPrefix: '203.0.113.0/24'
	          sourcePortRange: '*'
	          destinationAddressPrefix: '10.0.1.0/24'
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
	            source_address_prefix: 203.0.113.0/24
	            destination_address_prefix: 10.0.1.0/24
	            destination_port_range: 3389
	```

For a service used by other machines, such as a database, allow their application security group instead of an address range:

=== "Terraform"

	```hcl
	resource "azurerm_network_security_rule" "postgres" {
	  name                                       = "postgres"
	  resource_group_name                        = azurerm_resource_group.shop.name
	  network_security_group_name                = azurerm_network_security_group.database.name
	  priority                                   = 200
	  direction                                  = "Inbound"
	  access                                     = "Allow"
	  protocol                                   = "Tcp"
	  source_application_security_group_ids      = [azurerm_application_security_group.application.id]
	  source_port_range                          = "*"
	  destination_application_security_group_ids = [azurerm_application_security_group.database.id]
	  destination_port_range                     = "5432"
	}
	```

- To administer virtual machines, use Azure Bastion. The machines then need no public address and no open port.
- Place databases and internal services in subnets without public addresses, so that a mistake in a rule does not expose them.
- Remove the rules that nobody uses. Each new machine of the subnet receives them as well.
