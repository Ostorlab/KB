API Gateway can call an AWS service by itself, without a function between them. For example, a method can put the body of a request in a queue, start a workflow, or read a table. API Gateway makes this call with its own role.

The method of this finding has no authorization, and the API is on the internet. When a method calls a function, the code of the function can still check the caller. Here there is no code, so **nothing checks who sends the request**.

The consequence depends on the service and on the role:

- **Queues, topics and event buses:** an attacker sends false messages, which the rest of the application trusts.
- **Tables and buckets:** an attacker reads or changes the data.
- **Workflows and batch jobs:** an attacker starts as many as they want, and the owner pays for them.

The following configurations let anyone send messages to a queue:

=== "Terraform"

	```hcl
	resource "aws_api_gateway_rest_api" "orders" {
	  name = "orders"
	}

	resource "aws_api_gateway_method" "create" {
	  rest_api_id   = aws_api_gateway_rest_api.orders.id
	  resource_id   = aws_api_gateway_resource.orders.id
	  http_method   = "POST"
	  authorization = "NONE"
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
	      AuthorizationType: NONE
	      Integration:
	        Type: AWS
	        IntegrationHttpMethod: POST
	        Credentials: !GetAtt ApiRole.Arn
	        Uri: !Sub arn:aws:apigateway:${AWS::Region}:sqs:path/${AWS::AccountId}/orders
	```
