The project has the visibility `PUBLIC_READ`. Anyone who has its public address can read the **results, the logs and the artifacts of all its builds**, without an AWS account. This includes the builds that ran before the project became public.

Build logs show more than expected: the names of internal servers and packages, parts of the source code, and the values of environment variables that a command printed. The artifacts contain the application itself. An attacker can find credentials there, or study the code of a private application to find its vulnerabilities.

Public builds are useful for an open source project. For any other project, they disclose private information. The following configurations make the builds public:

=== "Terraform"

	```hcl
	resource "aws_codebuild_project" "shop" {
	  name                 = "shop"
	  service_role         = aws_iam_role.build.arn
	  project_visibility   = "PUBLIC_READ"
	  resource_access_role = aws_iam_role.public_logs.arn

	  artifacts {
	    type = "NO_ARTIFACTS"
	  }

	  environment {
	    compute_type = "BUILD_GENERAL1_SMALL"
	    image        = "aws/codebuild/standard:7.0"
	    type         = "LINUX_CONTAINER"
	  }

	  source {
	    type     = "GITHUB"
	    location = "https://github.com/example/shop.git"
	  }
	}
	```

=== "CloudFormation"

	```yaml
	Resources:
	  Shop:
	    Type: AWS::CodeBuild::Project
	    Properties:
	      Name: shop
	      ServiceRole: !GetAtt BuildRole.Arn
	      Visibility: PUBLIC_READ
	      ResourceAccessRole: !GetAtt PublicLogsRole.Arn
	      Artifacts:
	        Type: NO_ARTIFACTS
	      Environment:
	        ComputeType: BUILD_GENERAL1_SMALL
	        Image: aws/codebuild/standard:7.0
	        Type: LINUX_CONTAINER
	      Source:
	        Type: GITHUB
	        Location: https://github.com/example/shop.git
	```
