Share the image or the snapshot only with the accounts that need it:

=== "Terraform"

	```hcl
	resource "aws_ami_launch_permission" "server" {
	  image_id   = aws_ami_from_instance.server.id
	  account_id = "111122223333"
	}

	resource "aws_db_snapshot" "orders" {
	  db_instance_identifier = aws_db_instance.orders.identifier
	  db_snapshot_identifier = "orders-export"
	  shared_accounts        = ["111122223333"]
	}
	```

=== "CloudFormation"

	```yaml
	Resources:
	  ServerDistribution:
	    Type: AWS::ImageBuilder::DistributionConfiguration
	    Properties:
	      Name: server
	      Distributions:
	        - Region: eu-west-1
	          AmiDistributionConfiguration:
	            Name: server-{{ imagebuilder:buildDate }}
	            LaunchPermissionConfiguration:
	              UserIds:
	                - "111122223333"
	```

- To share an image with your whole organization, use the ARN of the organization in the launch permission.
- Turn on the protection that blocks the public sharing of images and of EBS snapshots in each region. In Terraform, use `aws_ec2_image_block_public_access` and `aws_ebs_snapshot_block_public_access`.
- Encrypt the snapshots with your own KMS key. An encrypted database snapshot cannot be shared with everyone.
- If the content was public, treat it as disclosed: change every password and key that it contained, and check if the exposure of personal data must be reported.
- If you publish an image on purpose, build it from a clean system and never from a server that was in use.
