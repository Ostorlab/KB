A security group is the firewall of an AWS resource. The ranges `0.0.0.0/0` (IPv4) and `::/0` (IPv6) mean **every address on the internet**.

This is expected for a public website on port 443. It is dangerous for the services that administrators and applications use internally, such as SSH (22), Remote Desktop (3389), or databases like PostgreSQL (5432), MySQL (3306) and Redis (6379). It is worse when the rule opens all the ports.

Automated tools scan the whole internet for these ports all the time. When the resource has a public address, attackers can try passwords and stolen credentials, and exploit a vulnerability of the service as soon as it is published. When the resource has no public address, the rule has no direct effect, but it leaves the resource exposed as soon as the network changes.

The nodes of an EKS cluster are a special case. When a node group has an SSH key for the remote access but no source security group, AWS itself opens SSH on the nodes to the whole internet.

The following configurations open SSH to the whole internet:

=== "Terraform"

	```hcl
	resource "aws_security_group" "bastion" {
	  name   = "bastion"
	  vpc_id = aws_vpc.main.id
	}

	resource "aws_vpc_security_group_ingress_rule" "ssh" {
	  security_group_id = aws_security_group.bastion.id
	  cidr_ipv4         = "0.0.0.0/0"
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
	        - CidrIp: 0.0.0.0/0
	          IpProtocol: tcp
	          FromPort: 22
	          ToPort: 22
	```

=== "Ansible"

	```yaml
	- hosts: localhost
	  tasks:
	    - amazon.aws.ec2_security_group:
	        name: shop-admin
	        description: Administration of the shop
	        vpc_id: vpc-0123456789abcdef0
	        rules:
	          - proto: tcp
	            ports: 22
	            cidr_ip: 0.0.0.0/0
	```
