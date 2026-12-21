Name the exact principals that need the role. For another account, use the ARN of the role that calls yours. For an AWS service, use the `Service` principal of this service:

=== "Terraform"

	```hcl
	resource "aws_iam_role" "reports" {
	  name = "reports"

	  assume_role_policy = jsonencode({
	    Version = "2012-10-17"
	    Statement = [{
	      Effect    = "Allow"
	      Action    = "sts:AssumeRole"
	      Principal = { AWS = "arn:aws:iam::111122223333:role/report-generator" }
	    }]
	  })
	}
	```

=== "CloudFormation"

	```yaml
	Resources:
	  ReportsRole:
	    Type: AWS::IAM::Role
	    Properties:
	      RoleName: reports
	      AssumeRolePolicyDocument:
	        Version: "2012-10-17"
	        Statement:
	          - Effect: Allow
	            Action: sts:AssumeRole
	            Principal:
	              AWS: arn:aws:iam::111122223333:role/report-generator
	```

- When all the accounts of your organization need the role, keep the condition in the same statement: `"Condition": { "StringEquals": { "aws:PrincipalOrgID": "o-exampleorgid" } }`.
- When a third party needs the role, name its account and require an external ID with the `sts:ExternalId` condition key.
- Search the CloudTrail logs for `AssumeRole` events on this role that come from unknown accounts. If you find some, revoke the active sessions of the role and review what they did.
- Use IAM Access Analyzer to find the other roles and resources that are shared outside of your account.
