An Azure storage container is **private** by default: every request must be authorized. The access level of the container can remove this protection:

- `blob`: anyone who knows the address of a file can read it.
- `container`: anyone can also list the files, which makes it easy to find the interesting ones.

No Azure account is needed. The address of a storage account is a public domain name, and attackers use word lists to guess the names of accounts, containers and files. A container opened for some images often receives backups, logs, exports or documents of customers later.

The setting has an effect only when the storage account accepts anonymous access. This depends on the `allow_nested_items_to_be_public` setting, whose default value changed between the versions of the Terraform provider.

The following configuration lets anyone list and read the files of a container:

=== "Terraform"

	```hcl
	resource "azurerm_storage_account" "shop" {
	  name                            = "exampleshop"
	  resource_group_name             = azurerm_resource_group.shop.name
	  location                        = azurerm_resource_group.shop.location
	  account_tier                    = "Standard"
	  account_replication_type        = "LRS"
	  allow_nested_items_to_be_public = true
	}

	resource "azurerm_storage_container" "exports" {
	  name                  = "exports"
	  storage_account_id    = azurerm_storage_account.shop.id
	  container_access_type = "container"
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
	    allowBlobPublicAccess: true
	  }

	  resource blobs 'blobServices' = {
	    name: 'default'

	    resource exports 'containers' = {
	      name: 'exports'
	      properties: {
	        publicAccess: 'Container'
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
	        allow_blob_public_access: true

	    - azure.azcollection.azure_rm_storageblob:
	        resource_group: shop
	        storage_account_name: exampleshop
	        container: exports
	        public_access: container
	```
