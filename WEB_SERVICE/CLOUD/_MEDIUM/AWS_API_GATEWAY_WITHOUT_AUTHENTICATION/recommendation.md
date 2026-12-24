Ask for an identity in the method. The type depends on who calls the API: `AWS_IAM` for other AWS workloads, `COGNITO_USER_POOLS` for the users of an application, and `CUSTOM` for any other login.

=== "Terraform"

	```hcl
	resource "aws_api_gateway_rest_api" "orders" {
	  name = "orders"
	}

	resource "aws_api_gateway_method" "create" {
	  rest_api_id   = aws_api_gateway_rest_api.orders.id
	  resource_id   = aws_api_gateway_resource.orders.id
	  http_method   = "POST"
	  authorization = "AWS_IAM"
	}

	resource "aws_api_gateway_integration" "create" {
	  rest_api_id             = aws_api_gateway_rest_api.orders.id
	  resource_id             = aws_api_gateway_resource.orders.id
	  http_method             = aws_api_gateway_method.create.http_method
	  type                    = "AWS"
	  integration_http_method = "POST"
	  credentials             = aws_iam_role.api.arn
	  uri                     = "arn:aws:apigateway:eu-west-1:sqs:path/${var.account_id}/orders"
	}
	```

=== "CloudFormation"

	```yaml
	Resources:
	  Orders:
	    Type: AWS::ApiGateway::RestApi
	    Properties:
	      Name: orders

	  CreateOrder:
	    Type: AWS::ApiGateway::Method
	    Properties:
	      RestApiId: !Ref Orders
	      ResourceId: !Ref OrdersResource
	      HttpMethod: POST
	      AuthorizationType: AWS_IAM
	      Integration:
	        Type: AWS
	        IntegrationHttpMethod: POST
	        Credentials: !GetAtt ApiRole.Arn
	        Uri: !Sub arn:aws:apigateway:${AWS::Region}:sqs:path/${AWS::AccountId}/orders
	```

- An API key is not an authentication. It identifies a client to count its requests, and clients often publish it by mistake.
- For a webhook, whose sender can't log in, call a function that checks the signature of the request before it does anything else.
- Give the role of the API only the action and the resource that the method needs.
- For an HTTP API, set `authorization_type` on each route. Its default is `NONE`.
- Set limits on the number of requests, and validate their content with a model.
