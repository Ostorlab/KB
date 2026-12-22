The access level of an HTTP function decides who can call it. With the level `anonymous`, Azure checks **nothing**: anyone who knows the address of the function can call it. The address is easy to guess, because it is built from the names of the application and of the function.

An attacker can then:

- Use the function as your application does, for example to read data or to start an operation.
- Send unexpected input directly to the code, to look for vulnerabilities.
- Call the function a very large number of times, which increases your costs.

This level can be intended, for example for a public page or for an external service that signs its requests. In this case, the code of the function must check each request itself.

The following function can be called by anyone:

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
	        authLevel = "anonymous"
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
	            authLevel: 'anonymous'
	          }
	        ]
	      }
	    }
	  }
	}
	```
