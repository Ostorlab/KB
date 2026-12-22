By default, only authenticated identities can download the images of an Azure container registry. The setting `anonymous_pull_enabled` removes this protection for **all the images** of the registry: anyone can download them without an account.

A container image contains more than a program. An attacker can extract from its layers:

- The code of the application, and its internal addresses and configuration.
- The secrets that were copied during the build, even when a later step of the build deleted them.
- The list and the versions of the installed packages, to look for known vulnerabilities.

This is expected for a registry that only holds images made for the public. It is a problem when the registry also receives internal images, because the setting cannot be limited to some repositories.

The following registry is open to everyone:

=== "Terraform"

	```hcl
	resource "azurerm_container_registry" "shop" {
	  name                   = "exampleshop"
	  resource_group_name    = azurerm_resource_group.shop.name
	  location               = azurerm_resource_group.shop.location
	  sku                    = "Standard"
	  anonymous_pull_enabled = true
	}
	```

=== "Bicep"

	```bicep
	resource images 'Microsoft.ContainerRegistry/registries@2023-07-01' = {
	  name: 'exampleshop'
	  location: location
	  sku: {
	    name: 'Standard'
	  }
	  properties: {
	    anonymousPullEnabled: true
	  }
	}
	```
