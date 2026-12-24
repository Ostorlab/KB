A Service Fabric cluster uses a certificate for three things: the trust between its nodes, the encryption of its management address, and the identity of its administrators.

A cluster without a certificate is not secured. It has two addresses for administration: the client endpoint, usually on the port 19000, and the HTTP endpoint, usually on the port 19080. Both accept the commands of **anonymous users**. An attacker who reaches one of them can:

- Install an application on the cluster, and so run code on its machines.
- Stop or replace the applications that run on it.
- Read the configuration of the applications, which often contains credentials.

The following cluster has no certificate:

=== "Terraform"

	```hcl
	resource "azurerm_service_fabric_cluster" "orders" {
	  name                = "orders"
	  resource_group_name = azurerm_resource_group.shop.name
	  location            = azurerm_resource_group.shop.location
	  reliability_level   = "Bronze"
	  upgrade_mode        = "Automatic"
	  vm_image            = "Windows"
	  management_endpoint = "http://orders.westeurope.cloudapp.azure.com:19080"

	  node_type {
	    name                 = "default"
	    instance_count       = 3
	    is_primary           = true
	    client_endpoint_port = 19000
	    http_endpoint_port   = 19080
	  }
	}
	```

=== "Bicep"

	```bicep
	resource orders 'Microsoft.ServiceFabric/clusters@2021-06-01' = {
	  name: 'orders'
	  location: location
	  properties: {
	    reliabilityLevel: 'Bronze'
	    upgradeMode: 'Automatic'
	    vmImage: 'Windows'
	    managementEndpoint: 'http://orders.westeurope.cloudapp.azure.com:19080'
	    nodeTypes: [
	      {
	        name: 'default'
	        vmInstanceCount: 3
	        isPrimary: true
	        clientConnectionEndpointPort: 19000
	        httpGatewayEndpointPort: 19080
	      }
	    ]
	  }
	}
	```
