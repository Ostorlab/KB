If the application does not need guests, turn their access off:

=== "Terraform"

	```hcl
	resource "aws_cognito_identity_pool" "app" {
	  identity_pool_name               = "shop"
	  allow_unauthenticated_identities = false

	  cognito_identity_providers {
	    client_id               = aws_cognito_user_pool_client.app.id
	    provider_name           = aws_cognito_user_pool.app.endpoint
	    server_side_token_check = true
	  }
	}
	```

=== "CloudFormation"

	```yaml
	Resources:
	  AppIdentities:
	    Type: AWS::Cognito::IdentityPool
	    Properties:
	      IdentityPoolName: shop
	      AllowUnauthenticatedIdentities: false
	      CognitoIdentityProviders:
	        - ClientId: !Ref AppClient
	          ProviderName: !GetAtt AppUsers.ProviderName
	          ServerSideTokenCheck: true
	```

If it needs them, treat the role for guests as public:

- Allow only the exact actions and resources that a visitor without an account needs. Never use a wildcard.
- Use a role that is different from the one of the users who are logged in.
- Keep `allow_classic_flow` off. In the enhanced flow, AWS also limits the services that a guest can use.
- Test what the role allows: ask the pool for credentials without a login, and try to list the buckets and the tables.
