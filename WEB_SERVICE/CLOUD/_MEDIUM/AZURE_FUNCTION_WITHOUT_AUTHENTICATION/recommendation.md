Require a key at least. With the level `function`, Azure refuses the requests that do not contain the key of the function:

=== "Terraform"

	```hcl
	config_json = jsonencode({
	  bindings = [
	    {
	      type      = "httpTrigger"
	      direction = "in"
	      name      = "request"
	      authLevel = "function"
	      methods   = ["post"]
	    },
	    {
	      type      = "http"
	      direction = "out"
	      name      = "$return"
	    },
	  ]
	})
	```

=== "Bicep"

	```bicep
	resource orders 'Microsoft.Web/sites@2024-04-01' = {
	  name: 'example-shop-orders'
	  location: location
	  kind: 'functionapp,linux'
	  properties: {
	    serverFarmId: plan.id
	    httpsOnly: true
	  }

	  resource list 'functions' = {
	    name: 'list'
	    properties: {
	      config: {
	        bindings: [
	          {
	            type: 'httpTrigger'
	            direction: 'in'
	            name: 'request'
	            authLevel: 'function'
	          }
	        ]
	      }
	    }
	  }
	}
	```

A key is shared by all the callers and does not tell who they are. When people or other applications call the function, turn on the authentication of the application with Microsoft Entra ID, and refuse the requests without an identity. If only your own network uses the function, turn off its public access:

=== "Terraform"

	```hcl
	resource "azurerm_linux_function_app" "shop" {
	  name                          = "example-shop"
	  resource_group_name           = azurerm_resource_group.shop.name
	  location                      = azurerm_resource_group.shop.location
	  service_plan_id               = azurerm_service_plan.shop.id
	  storage_account_name          = azurerm_storage_account.shop.name
	  storage_uses_managed_identity = true
	  public_network_access_enabled = false

	  site_config {}
	}
	```

- When the function must stay public, check the origin of each request in the code, for example the signature that the external service adds.
- Keep the keys out of the source code, and replace them regularly.
