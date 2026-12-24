A **machine image** (AMI) is a copy of the disk of a server, and a **database snapshot** is a copy of all the data of a database. AWS can share both with chosen accounts, or with everyone. Here, the value `all` shares them with every AWS account.

Anyone with an AWS account can then start a server from the image, or restore the database in their own account, and read the content without any limit of time. A snapshot gives all the records of the database. An image often contains source code, configuration files, SSH keys and passwords that were left on the disk. People search the public images and snapshots continuously for this kind of data, and removing the sharing later does not remove the copies that were already made.

The following configurations share an image with everyone. The Terraform one also shares a database snapshot:

=== "Terraform"

	```hcl
	resource "aws_ami_launch_permission" "server" {
	  image_id = aws_ami_from_instance.server.id
	  group    = "all"
	}

	resource "aws_db_snapshot" "orders" {
	  db_instance_identifier = aws_db_instance.orders.identifier
	  db_snapshot_identifier = "orders-export"
	  shared_accounts        = ["all"]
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
	              UserGroups:
	                - all
	```
