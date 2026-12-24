Refuse passwords, and use an SSH key:

=== "Terraform"

	```hcl
	resource "azurerm_linux_virtual_machine" "tools" {
	  name                            = "tools"
	  resource_group_name             = azurerm_resource_group.shop.name
	  location                        = azurerm_resource_group.shop.location
	  size                            = "Standard_B2s"
	  network_interface_ids           = [azurerm_network_interface.tools.id]
	  admin_username                  = "operator"
	  disable_password_authentication = true

	  admin_ssh_key {
	    username   = "operator"
	    public_key = file("keys/operator.pub")
	  }

	  os_disk {
	    caching              = "ReadWrite"
	    storage_account_type = "Standard_LRS"
	  }

	  source_image_id = data.azurerm_shared_image.ubuntu.id
	}
	```

=== "Bicep"

	```bicep
	resource shop 'Microsoft.Network/networkSecurityGroups@2024-05-01' = {
	  name: 'shop'
	  location: location
	  properties: {
	    securityRules: [
	      {
	        name: 'ssh'
	        properties: {
	          access: 'Allow'
	          direction: 'Inbound'
	          priority: 100
	          protocol: 'Tcp'
	          sourceAddressPrefix: '203.0.113.0/24'
	          sourcePortRange: '*'
	          destinationAddressPrefix: '*'
	          destinationPortRange: '22'
	        }
	      }
	    ]
	  }
	}

	resource address 'Microsoft.Network/publicIPAddresses@2024-05-01' = {
	  name: 'worker'
	  location: location
	  sku: {
	    name: 'Standard'
	  }
	  properties: {
	    publicIPAllocationMethod: 'Static'
	  }
	}

	resource network 'Microsoft.Network/networkInterfaces@2024-05-01' = {
	  name: 'worker'
	  location: location
	  properties: {
	    networkSecurityGroup: {
	      id: shop.id
	    }
	    ipConfigurations: [
	      {
	        name: 'main'
	        properties: {
	          publicIPAddress: {
	            id: address.id
	          }
	          subnet: {
	            id: subnetId
	          }
	        }
	      }
	    ]
	  }
	}

	resource worker 'Microsoft.Compute/virtualMachines@2024-07-01' = {
	  name: 'worker'
	  location: location
	  properties: {
	    osProfile: {
	      computerName: 'worker'
	      adminUsername: 'operator'
	      linuxConfiguration: {
	        disablePasswordAuthentication: true
	        ssh: {
	          publicKeys: [
	            {
	              path: '/home/operator/.ssh/authorized_keys'
	              keyData: operatorPublicKey
	            }
	          ]
	        }
	      }
	    }
	    networkProfile: {
	      networkInterfaces: [
	        {
	          id: network.id
	        }
	      ]
	    }
	  }
	}
	```

Then close the SSH port to the internet. Allow the address range of your office or of your VPN only:

=== "Terraform"

	```hcl
	resource "azurerm_network_security_group" "tools" {
	  name                = "tools"
	  resource_group_name = azurerm_resource_group.shop.name
	  location            = azurerm_resource_group.shop.location

	  security_rule {
	    name                       = "ssh"
	    priority                   = 100
	    direction                  = "Inbound"
	    access                     = "Allow"
	    protocol                   = "Tcp"
	    source_address_prefix      = "203.0.113.0/24"
	    source_port_range          = "*"
	    destination_address_prefix = "*"
	    destination_port_range     = "22"
	  }
	}
	```

- Azure Bastion gives access to the machines without a public address and without an open port.
- Terraform replaces the machine when `disable_password_authentication` changes. If you cannot replace it now, set `PasswordAuthentication no` in the configuration of the SSH server, check the result with `sudo sshd -T`, and plan the replacement for later.
- Read `/var/log/auth.log` on the machine, and look for successful logins from unknown addresses.
