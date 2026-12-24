The code searches for a machine image by its name and takes the most recent one. It does not say **who must own the image**. Anyone can publish a public image in AWS, and give it any name.

An attacker publishes an image whose name matches the search, with a more recent date. The next time the code runs, the search returns their image, and the new servers start from it. The attacker then runs their own code on these servers, with the AWS role that the servers have, inside your network. Researchers called this attack *whoAMI* in 2025, and found it in many public projects.

Nothing shows the change. The name of the image is the expected one, and only its owner is different.

The following configuration accepts an image from anyone:

=== "Terraform"

	```hcl
	data "aws_ami" "ubuntu" {
	  most_recent = true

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
