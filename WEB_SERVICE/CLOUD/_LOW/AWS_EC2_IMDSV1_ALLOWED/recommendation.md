Require IMDSv2:

=== "Terraform"

	```hcl
	resource "aws_instance" "web" {
	  ami           = data.aws_ami.web.id
	  instance_type = "t3.small"

	  metadata_options {
	    http_endpoint = "enabled"
	    http_tokens   = "required"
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
	        HttpTokens: required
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
	          http_tokens: required
	```

- Write the setting explicitly. When it is missing, the result depends on the settings of the account and of the machine image.
- Apply the same setting to the launch templates, which also have a metadata options section.
- Before the change, check that nothing on the instance still uses version 1. The CloudWatch metric `MetadataNoToken` counts these calls. Update the old AWS SDKs and tools first.
- When containers on the instance need the metadata service, the hop limit of the response may need the value `2`. Keep it at `1` in the other cases.
- When nothing uses the metadata service, turn it off by setting the endpoint to `disabled`.
- Set IMDSv2 as the default for the account, so that new instances use it even when their configuration does not mention it.
