Make the project private. Without the visibility setting, it is private by default:

=== "Terraform"

	```hcl
	resource "aws_codebuild_project" "shop" {
	  name               = "shop"
	  service_role       = aws_iam_role.build.arn
	  project_visibility = "PRIVATE"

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
	      Visibility: PRIVATE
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

- Search the logs of the past builds for secrets, and replace each one that you find.
- Read the secrets of a build from Secrets Manager or Parameter Store, and never print them.
- If the project must stay public, give the role that reads the logs access to the logs and the artifacts of this project only.
