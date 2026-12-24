Allow only the sources that need the service. For a service used by people, use the address range of your office or your VPN:

=== "Terraform"

	```hcl
	resource "aws_vpc_security_group_ingress_rule" "ssh" {
	  security_group_id = aws_security_group.bastion.id
	  description       = "SSH from the company VPN"
	  cidr_ipv4         = "203.0.113.0/24"
	  ip_protocol       = "tcp"
	  from_port         = 22
	  to_port           = 22
	}
	```

=== "CloudFormation"

	```yaml
	Resources:
	  BastionSecurityGroup:
	    Type: AWS::EC2::SecurityGroup
	    Properties:
	      GroupDescription: Bastion
	      VpcId: !Ref Vpc
	      SecurityGroupIngress:
	        - Description: SSH from the company VPN
	          CidrIp: 203.0.113.0/24
	          IpProtocol: tcp
	          FromPort: 22
	          ToPort: 22
	```

=== "Ansible"

	```yaml
	- hosts: localhost
	  tasks:
	    - amazon.aws.ec2_security_group:
	        name: bastion
	        description: Bastion
	        vpc_id: vpc-0123456789abcdef0
	        rules:
	          - proto: tcp
	            ports: 22
	            cidr_ip: 203.0.113.0/24
	            rule_desc: SSH from the company VPN
	```

For a service used by another resource of the same network, such as a database, allow the security group of this resource instead of an address range:

=== "Terraform"

	```hcl
	resource "aws_vpc_security_group_ingress_rule" "postgres" {
	  security_group_id            = aws_security_group.database.id
	  referenced_security_group_id = aws_security_group.application.id
	  ip_protocol                  = "tcp"
	  from_port                    = 5432
	  to_port                      = 5432
	}
	```

=== "CloudFormation"

	```yaml
	Resources:
	  DatabaseSecurityGroup:
	    Type: AWS::EC2::SecurityGroup
	    Properties:
	      GroupDescription: Database
	      VpcId: !Ref Vpc
	      SecurityGroupIngress:
	        - SourceSecurityGroupId: !GetAtt ApplicationSecurityGroup.GroupId
	          IpProtocol: tcp
	          FromPort: 5432
	          ToPort: 5432
	```

=== "Ansible"

	```yaml
	- hosts: localhost
	  tasks:
	    - amazon.aws.ec2_security_group:
	        name: database
	        description: Database
	        vpc_id: vpc-0123456789abcdef0
	        rules:
	          - proto: tcp
	            ports: 5432
	            group_id: sg-0123456789abcdef0
	```

- To administer EC2 instances, use Session Manager. It needs no open port at all.
- Place databases and internal services in private subnets, so that a mistake in a security group does not expose them.
- Check the IPv6 rules as well. A rule on `::/0` exposes the service in the same way.
- In an EKS node group, give the setting `source_security_group_ids` together with the SSH key, or remove the key.
