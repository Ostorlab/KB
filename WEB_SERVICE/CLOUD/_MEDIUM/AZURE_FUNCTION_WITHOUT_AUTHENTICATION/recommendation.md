Require a key at least. With the level `function`, Azure refuses the requests that do not contain the key of the function:

=== "Terraform"

	```hcl
	resource "azurerm_function_app_function" "orders" {
	  name            = "orders"
	  function_app_id = azurerm_linux_function_app.shop.id
	  language        = "Python"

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
	}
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

A key is shared by all the callers and does not tell who they are. When people or other applications call the function, turn on the authentication of the application with Microsoft Entra ID, and refuse the requests without an identity:

=== "Terraform"

	```hcl
	resource "azurerm_linux_function_app" "shop" {
	  name                          = "example-shop"
	  resource_group_name           = azurerm_resource_group.shop.name
	  location                      = azurerm_resource_group.shop.location
	  service_plan_id               = azurerm_service_plan.shop.id
	  storage_account_name          = azurerm_storage_account.shop.name
	  storage_uses_managed_identity = true

	  site_config {}

	  auth_settings_v2 {
	    auth_enabled           = true
	    require_authentication = true
	    unauthenticated_action = "Return401"

	    active_directory_v2 {
	      client_id            = azuread_application.shop.client_id
	      tenant_auth_endpoint = "https://login.microsoftonline.com/${data.azurerm_client_config.current.tenant_id}/v2.0"
	    }

	    login {}
	  }
	}
	```

If only your own network uses the function, turn off its public access:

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
