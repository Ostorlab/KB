Several roles give control of all the resources of an Azure subscription:

- The role `Owner`, which allows every action, the management of the permissions included.
- The role `Contributor`, which can create, change and delete every resource. It can run commands on the virtual machines and read the keys of the storage accounts, but it cannot manage the permissions.
- The roles `User Access Administrator` and `Role Based Access Control Administrator`, which can only manage permissions. Their owner can give the role `Owner` to anyone, itself included.
- A custom role that allows the action `*`, or the actions that write role assignments and role definitions. Its owner can also give itself any permission.

These roles are dangerous on the identity of an application, a virtual machine or a deployment pipeline. An attacker who takes control of it can read the data of the subscription, start new machines, and delete the resources and their backups.

The following configurations give full control of the subscription:

=== "Terraform"

	```hcl
	resource "azurerm_role_assignment" "deployment" {
	  scope                = data.azurerm_subscription.current.id
	  role_definition_name = "Owner"
	  principal_type       = "ServicePrincipal"
	  principal_id         = azurerm_user_assigned_identity.deployment.principal_id
	}

	resource "azurerm_role_definition" "operator" {
	  name  = "operator"
	  scope = data.azurerm_subscription.current.id

	  permissions {
	    actions = ["*"]
	  }
	}
	```

=== "Bicep"

	```bicep
	targetScope = 'subscription'

	resource deployment 'Microsoft.Authorization/roleAssignments@2022-04-01' = {
	  name: guid(subscription().id, deploymentPrincipalId, 'owner')
	  properties: {
	    principalId: deploymentPrincipalId
	    principalType: 'ServicePrincipal'
	    roleDefinitionId: subscriptionResourceId('Microsoft.Authorization/roleDefinitions', '8e3af657-a8ff-443c-a75c-2fe8c4bcb635')
	  }
	}

	resource operator 'Microsoft.Authorization/roleDefinitions@2022-04-01' = {
	  name: guid(subscription().id, 'operator')
	  properties: {
	    roleName: 'operator'
	    type: 'CustomRole'
	    assignableScopes: [subscription().id]
	    permissions: [
	      {
	        actions: ['*']
	      }
	    ]
	  }
	}
	```
