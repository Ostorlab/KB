Each EC2 instance can call a local address, `169.254.169.254`, to read its **metadata**. When the instance has an IAM role, this service also returns the temporary credentials of the role.

The service has two versions. With version 1 (IMDSv1), one simple `GET` request is enough. With version 2 (IMDSv2), the caller must first obtain a session token with a `PUT` request, and then send it in a header.

The difference matters when an application on the instance has a server-side request forgery (SSRF) vulnerability, which lets an attacker choose a URL that the server will call. Such a flaw usually allows only simple `GET` requests. With IMDSv1, this is enough to read the credentials of the role and to use them from outside. With IMDSv2, the attack fails in most cases, because the attacker cannot send the `PUT` request or the header.

The following configurations accept both versions:

=== "Terraform"

	```hcl
	resource "aws_instance" "web" {
	  ami           = data.aws_ami.web.id
	  instance_type = "t3.small"

	  metadata_options {
	    http_endpoint = "enabled"
	    http_tokens   = "optional"
	  }
	}
	```

=== "CloudFormation"

	```yaml
	Resources:
	  Web:
	    Type: AWS::EC2::Instance
	    Properties:
	      ImageId: !Ref WebImageId
	      InstanceType: t3.small
	      MetadataOptions:
	        HttpEndpoint: enabled
	        HttpTokens: optional
	```

=== "Ansible"

	```yaml
	- hosts: localhost
	  tasks:
	    - amazon.aws.ec2_instance:
	        name: web
	        image_id: ami-0123456789abcdef0
	        instance_type: t3.small
	        metadata_options:
	          http_endpoint: enabled
	          http_tokens: optional
	```
