Name the resource that calls the function:

=== "Terraform"

	```hcl
	resource "aws_lambda_permission" "api" {
	  statement_id  = "AllowApiGateway"
	  action        = "lambda:InvokeFunction"
	  function_name = aws_lambda_function.orders.function_name
	  principal     = "apigateway.amazonaws.com"
	  source_arn    = "${aws_api_gateway_rest_api.orders.execution_arn}/*"
	}
	```

=== "CloudFormation"

	```yaml
	Resources:
	  ApiPermission:
	    Type: AWS::Lambda::Permission
	    Properties:
	      Action: lambda:InvokeFunction
	      FunctionName: !Ref OrdersFunction
	      Principal: apigateway.amazonaws.com
	      SourceArn: !Sub arn:aws:execute-api:${AWS::Region}:${AWS::AccountId}:${OrdersApi}/*
	```

- For S3, also give `source_account`. The ARN of a bucket does not contain an account, and someone else can create a bucket with the same name after you delete yours.
- For an Alexa skill, give the ID of the skill in `event_source_token`.
- When the resource is not known yet, give `source_account` alone. The service then works only for your account.
- Check the old permissions of the function with `aws lambda get-policy`. A permission that nobody uses must be removed.
