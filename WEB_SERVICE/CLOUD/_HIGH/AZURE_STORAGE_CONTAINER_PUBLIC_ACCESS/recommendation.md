Make the container private, and refuse anonymous access for the whole storage account, so that a mistake on one container has no effect:

=== "Terraform"

	```hcl
	resource "azurerm_storage_account" "shop" {
	  name                            = "exampleshop"
	  resource_group_name             = azurerm_resource_group.shop.name
	  location                        = azurerm_resource_group.shop.location
	  account_tier                    = "Standard"
	  account_replication_type        = "LRS"
	  allow_nested_items_to_be_public = false
	}

	resource "azurerm_storage_container" "exports" {
	  name                  = "exports"
	  storage_account_id    = azurerm_storage_account.shop.id
	  container_access_type = "private"
	}
	```

=== "Bicep"

	```bicep
	resource shop 'Microsoft.Storage/storageAccounts@2023-05-01' = {
	  name: 'exampleshop'
	  location: location
	  kind: 'StorageV2'
	  sku: {
	    name: 'Standard_LRS'
	  }
	  properties: {
	    allowBlobPublicAccess: false
	  }

	  resource blobs 'blobServices' = {
	    name: 'default'

	    resource exports 'containers' = {
	      name: 'exports'
	      properties: {
	        publicAccess: 'None'
	      }
	    }
	  }
	}
	```

=== "Ansible"

	```yaml
	- hosts: localhost
	  tasks:
	    - azure.azcollection.azure_rm_storageaccount:
	        resource_group: shop
	        name: exampleshop
	        account_type: Standard_LRS
	        allow_blob_public_access: false

	    - azure.azcollection.azure_rm_storageblob:
	        resource_group: shop
	        storage_account_name: exampleshop
	        container: exports
	```

Give access to the applications that need the files with a role on the container:

=== "Terraform"

	```hcl
	resource "azurerm_role_assignment" "reports" {
	  scope                = azurerm_storage_container.exports.id
	  role_definition_name = "Storage Blob Data Reader"
	  principal_id         = azurerm_user_assigned_identity.reports.principal_id
	}
	```

- To share one file with someone outside, create a shared access signature with a short lifetime.
- To publish the files of a website, use the static website feature of the storage account, or a content delivery network. Neither needs anonymous access to your other containers.
- If the container was public, check the storage logs for the files that were read, and replace the secrets they contain.
