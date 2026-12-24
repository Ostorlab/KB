Create the cluster with a certificate, and let the administrators log in with Microsoft Entra ID. The management address then uses HTTPS:

=== "Terraform"

	```hcl
	resource "azurerm_service_fabric_cluster" "orders" {
	  name                = "orders"
	  resource_group_name = azurerm_resource_group.shop.name
	  location            = azurerm_resource_group.shop.location
	  reliability_level   = "Bronze"
	  upgrade_mode        = "Automatic"
	  vm_image            = "Windows"
	  management_endpoint = "https://orders.westeurope.cloudapp.azure.com:19080"

	  certificate {
	    thumbprint      = azurerm_key_vault_certificate.orders.thumbprint
	    x509_store_name = "My"
	  }

	  azure_active_directory {
	    tenant_id              = data.azurerm_client_config.current.tenant_id
	    cluster_application_id = azuread_application.orders_cluster.client_id
	    client_application_id  = azuread_application.orders_client.client_id
	  }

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
	    managementEndpoint: 'https://orders.westeurope.cloudapp.azure.com:19080'
	    certificate: {
	      thumbprint: clusterCertificateThumbprint
	      x509StoreName: 'My'
	    }
	    azureActiveDirectory: {
	      tenantId: subscription().tenantId
	      clusterApplication: clusterApplicationId
	      clientApplication: clientApplicationId
	    }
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

- Limit the ports 19000 and 19080 to the addresses of your administrators and of your deployment tools with a network security group.
- For a new cluster, use a Service Fabric managed cluster. Azure creates and renews its certificates.
- If the cluster was open to the internet, look for applications that you did not install, and replace the credentials that they could read.
