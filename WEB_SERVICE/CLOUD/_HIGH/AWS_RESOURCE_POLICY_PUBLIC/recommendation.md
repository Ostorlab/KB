Name the accounts, the roles or the services that need the resource, and give each one only the actions that it uses. When the caller is an AWS service, add a condition on the resource that it acts for:

=== "Terraform"

	```hcl
	resource "aws_sqs_queue_policy" "orders" {
	  queue_url = aws_sqs_queue.orders.id
	  policy = jsonencode({
	    Version = "2012-10-17"
	    Statement = [
	      {
	        Effect    = "Allow"
	        Principal = { Service = "sns.amazonaws.com" }
	        Action    = "sqs:SendMessage"
	        Resource  = aws_sqs_queue.orders.arn
	        Condition = {
	          ArnEquals = { "aws:SourceArn" = aws_sns_topic.orders.arn }
	        }
	      },
	      {
	        Effect    = "Allow"
	        Principal = { AWS = "arn:aws:iam::111122223333:role/orders-worker" }
	        Action    = ["sqs:ReceiveMessage", "sqs:DeleteMessage"]
	        Resource  = aws_sqs_queue.orders.arn
	      },
	    ]
	  })
	}
	```

=== "CloudFormation"

	```yaml
	Resources:
	  OrdersPolicy:
	    Type: AWS::SQS::QueuePolicy
	    Properties:
	      Queues:
	        - !Ref Orders
	      PolicyDocument:
	        Version: "2012-10-17"
	        Statement:
	          - Effect: Allow
	            Principal:
	              Service: sns.amazonaws.com
	            Action: sqs:SendMessage
	            Resource: !GetAtt Orders.Arn
	            Condition:
	              ArnEquals:
	                aws:SourceArn: !Ref OrdersTopic
	          - Effect: Allow
	            Principal:
	              AWS: arn:aws:iam::111122223333:role/orders-worker
	            Action:
	              - sqs:ReceiveMessage
	              - sqs:DeleteMessage
	            Resource: !GetAtt Orders.Arn
	```

- To share a resource with your whole organization, keep the principal `*` and add a condition on `aws:PrincipalOrgID`.
- For a Lambda permission, set the source with `source_arn` and `source_account` in Terraform, or `SourceArn` and `SourceAccount` in CloudFormation.
- Turn on IAM Access Analyzer in each region that you use. It lists the resources that are open to other accounts.
- If the resource was open, search its activity in CloudTrail, and replace the secrets that anyone could read.
