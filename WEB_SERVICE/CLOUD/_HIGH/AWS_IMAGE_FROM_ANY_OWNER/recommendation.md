Name the owner of the image. It is the number of an AWS account, `amazon` for the images of AWS, or `self` for your own. `099720109477` is the account of Canonical, which publishes Ubuntu:

=== "Terraform"

	```hcl
	data "aws_ami" "ubuntu" {
	  most_recent = true
	  owners      = ["099720109477"]

	  filter {
	    name   = "name"
	    values = ["ubuntu/images/hvm-ssd-gp3/ubuntu-noble-24.04-amd64-server-*"]
	  }
	}

	resource "aws_instance" "web" {
	  ami           = data.aws_ami.ubuntu.id
	  instance_type = "t3.small"
	}
	```

- Check the servers that already run: compare the owner of their image with the one that you expect. If it is another one, treat the server as compromised.
- Update the AWS provider of Terraform to version 6 or later. It refuses such a search, unless `allow_unsafe_filter` is set.
- Turn on the setting *Allowed AMIs* of EC2 in each region, with the owners that you trust. The account then refuses every other image, also in the scripts and in the tools that are not in Terraform.
