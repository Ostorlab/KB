Name the exact resources of each sensitive action, here `secretsmanager:GetSecretValue` and `iam:PassRole`:

=== "Terraform"

	```hcl
	resource "aws_iam_role_policy" "worker" {
	  name = "worker"
	  role = aws_iam_role.worker.id

	  policy = jsonencode({
	    Version = "2012-10-17"
	    Statement = [
	      {
	        Effect   = "Allow"
	        Action   = "secretsmanager:GetSecretValue"
	        Resource = aws_secretsmanager_secret.worker.arn
	      },
	      {
	        Effect   = "Allow"
	        Action   = "ec2:RunInstances"
	        Resource = "*"
	      },
	      {
	        Effect   = "Allow"
	        Action   = "iam:PassRole"
	        Resource = aws_iam_role.rendering.arn
	        Condition = {
	          StringEquals = { "iam:PassedToService" = "ec2.amazonaws.com" }
	        }
	      }
	    ]
	  })
	}
	```

=== "CloudFormation"

	```yaml
	Resources:
	  WorkerPolicy:
	    Type: AWS::IAM::RolePolicy
	    Properties:
	      PolicyName: worker
	      RoleName: !Ref WorkerRole
	      PolicyDocument:
	        Version: "2012-10-17"
	        Statement:
	          - Effect: Allow
	            Action: secretsmanager:GetSecretValue
	            Resource: !Ref WorkerSecret
	          - Effect: Allow
	            Action: ec2:RunInstances
	            Resource: "*"
	          - Effect: Allow
	            Action: iam:PassRole
	            Resource: !GetAtt RenderingRole.Arn
	            Condition:
	              StringEquals:
	                iam:PassedToService: ec2.amazonaws.com
	```

- `iam:PassRole` is the most important one. Limit it to the roles that the identity must really pass, and never to a role with more permissions than its own.
- `ec2:RunInstances` keeps the resource `*` in this example. The new servers can only receive the role that `iam:PassRole` names, so the worker cannot use a more powerful one. To limit it too, name the images, the subnets and the security groups that it can use.
- A pipeline that creates roles needs some IAM actions. Limit them to a path, such as `role/applications/*`, and require a permissions boundary for every new role.
- Give the secrets of each application a common prefix, so a policy can name them without a wildcard for everything.
- If an application with such a policy was exposed, look in CloudTrail for the use of these actions, and change the secrets that it could read.
