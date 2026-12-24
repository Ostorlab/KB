List the actions that the identity needs, and the resources on which it needs them:

=== "Terraform"

	```hcl
	resource "aws_iam_policy" "deploy" {
	  name = "deploy"

	  policy = jsonencode({
	    Version = "2012-10-17"
	    Statement = [
	      {
	        Effect   = "Allow"
	        Action   = ["s3:PutObject", "s3:DeleteObject"]
	        Resource = "arn:aws:s3:::example-website/*"
	      },
	      {
	        Effect   = "Allow"
	        Action   = "cloudfront:CreateInvalidation"
	        Resource = "arn:aws:cloudfront::111122223333:distribution/EXAMPLEID"
	      }
	    ]
	  })
	}
	```

=== "CloudFormation"

	```yaml
	Resources:
	  DeployPolicy:
	    Type: AWS::IAM::ManagedPolicy
	    Properties:
	      ManagedPolicyName: deploy
	      PolicyDocument:
	        Version: "2012-10-17"
	        Statement:
	          - Effect: Allow
	            Action:
	              - s3:PutObject
	              - s3:DeleteObject
	            Resource: arn:aws:s3:::example-website/*
	          - Effect: Allow
	            Action: cloudfront:CreateInvalidation
	            Resource: arn:aws:cloudfront::111122223333:distribution/EXAMPLEID
	```

=== "Ansible"

	```yaml
	- hosts: localhost
	  tasks:
	    - amazon.aws.iam_managed_policy:
	        name: deploy
	        state: present
	        policy:
	          Version: "2012-10-17"
	          Statement:
	            - Effect: Allow
	              Action:
	                - s3:PutObject
	                - s3:DeleteObject
	              Resource: arn:aws:s3:::example-website/*
	            - Effect: Allow
	              Action: cloudfront:CreateInvalidation
	              Resource: arn:aws:cloudfront::111122223333:distribution/EXAMPLEID
	```

- To find the actions that an existing identity uses, generate a policy from its CloudTrail activity with IAM Access Analyzer, then review the result.
- Do not replace `*` with `iam:*`. An identity that can manage IAM can give itself all the other permissions.
- Give administrator access to people only, through a role with temporary credentials and multi-factor authentication.
- Use a permissions boundary for the identities that must create roles or policies, so that they cannot create one with more power than themselves.
