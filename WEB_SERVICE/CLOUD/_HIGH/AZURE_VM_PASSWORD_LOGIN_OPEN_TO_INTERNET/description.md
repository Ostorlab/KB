SSH gives full control of a Linux machine. Terraform creates Azure machines that accept SSH keys only, unless `disable_password_authentication` is `false`.

This machine accepts passwords. Its network interface has a public address, and its security group opens the SSH port to every address. Automatic tools scan the internet all the time for such machines, and try common passwords and stolen passwords on each of them. A key cannot be guessed, but a password can.

An attacker who finds the password controls the machine. They can read its data, use the identity that Azure gives to it, and attack the rest of the network from there.

The following machine accepts passwords from the whole internet:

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
	    source_address_prefix      = "*"
	    source_port_range          = "*"
	    destination_address_prefix = "*"
	    destination_port_range     = "22"
	  }
	}

	resource "azurerm_network_interface" "tools" {
	  name                = "tools"
	  resource_group_name = azurerm_resource_group.shop.name
	  location            = azurerm_resource_group.shop.location

	  ip_configuration {
	    name                          = "public"
	    subnet_id                     = azurerm_subnet.tools.id
	    private_ip_address_allocation = "Dynamic"
	    public_ip_address_id          = azurerm_public_ip.tools.id
	  }
	}

	resource "azurerm_network_interface_security_group_association" "tools" {
	  network_interface_id      = azurerm_network_interface.tools.id
	  network_security_group_id = azurerm_network_security_group.tools.id
	}

	resource "azurerm_linux_virtual_machine" "tools" {
	  name                            = "tools"
	  resource_group_name             = azurerm_resource_group.shop.name
	  location                        = azurerm_resource_group.shop.location
	  size                            = "Standard_B2s"
	  network_interface_ids           = [azurerm_network_interface.tools.id]
	  admin_username                  = "operator"
	  admin_password                  = var.admin_password
	  disable_password_authentication = false

	  os_disk {
	    caching              = "ReadWrite"
	    storage_account_type = "Standard_LRS"
	  }

	  source_image_id = data.azurerm_shared_image.ubuntu.id
	}
	```

=== "Bicep"

	```bicep
	param adminUsername string = 'operator'

	resource tools 'Microsoft.Network/networkSecurityGroups@2024-05-01' = {
	  name: 'tools'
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
	          sourceAddressPrefix: '*'
	          sourcePortRange: '*'
	          destinationAddressPrefix: '*'
	          destinationPortRange: '22'
	        }
	      }
	    ]
	  }
	}

	resource network 'Microsoft.Network/networkInterfaces@2024-05-01' = {
	  name: 'tools'
	  location: location
	  properties: {
	    networkSecurityGroup: {
	      id: tools.id
	    }
	    ipConfigurations: [
	      {
	        name: 'public'
	        properties: {
	          privateIPAllocationMethod: 'Dynamic'
	          publicIPAddress: {
	            id: publicAddressId
	          }
	          subnet: {
	            id: toolsSubnetId
	          }
	        }
	      }
	    ]
	  }
	}

	resource machine 'Microsoft.Compute/virtualMachines@2024-07-01' = {
	  name: 'tools'
	  location: location
	  properties: {
	    hardwareProfile: {
	      vmSize: 'Standard_B2s'
	    }
	    osProfile: {
	      computerName: 'tools'
	      adminUsername: adminUsername
	      adminPassword: adminPassword
	      linuxConfiguration: {
	        disablePasswordAuthentication: false
	      }
	    }
	    storageProfile: {
	      imageReference: {
	        id: ubuntuImageId
	      }
	      osDisk: {
	        createOption: 'FromImage'
	        caching: 'ReadWrite'
	        managedDisk: {
	          storageAccountType: 'Standard_LRS'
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
