**Move the function to a supported runtime.** The table of the supported runtimes in the AWS documentation gives the deprecation date of each one, so choose one with a date that is far away:

=== "Terraform"

	```hcl
	resource "aws_lambda_function" "orders" {
	  function_name = "orders"
	  role          = aws_iam_role.orders.arn
	  runtime       = "python3.14"
	  handler       = "orders.handle"
	  filename      = "orders.zip"
	}
	```

=== "CloudFormation"

	```yaml
	Resources:
	  Orders:
	    Type: AWS::Lambda::Function
	    Properties:
	      FunctionName: orders
	      Role: !GetAtt OrdersRole.Arn
	      Runtime: python3.14
	      Handler: orders.handle
	      Code:
	        S3Bucket: shop-code
	        S3Key: orders.zip
	```

=== "AWS SAM"

	```yaml
	Transform: AWS::Serverless-2016-10-31
	Resources:
	  Orders:
	    Type: AWS::Serverless::Function
	    Properties:
	      Runtime: python3.14
	      Handler: orders.handle
	      CodeUri: orders/
	```

=== "Ansible"

	```yaml
	- hosts: localhost
	  tasks:
	    - name: Create the orders function
	      amazon.aws.lambda:
	        name: orders
	        role: arn:aws:iam::123456789012:role/orders
	        runtime: python3.14
	        handler: orders.handle
	        zip_file: orders.zip
	```

- **Test the function with the new runtime first.** A new version of a language can remove functions, and some runtimes changed their operating system from Amazon Linux 2 to Amazon Linux 2023. Publish a version of the function and move an alias to it, so that you can go back.
- For Go, Rust and other compiled languages, use the runtime `provided.al2023` with a program named `bootstrap`. It replaces `go1.x`, `provided` and `provided.al2`.
- Keep the automatic runtime updates, which are the default. A runtime that is fixed to one version gets no patches either.
- A function that is a container image gets no updates from AWS at all: build it again regularly from a current base image.
- To find the other functions of the account with an old runtime, use the check **AWS Lambda Functions Using Deprecated Runtimes** of AWS Trusted Advisor.
