Place the domain in a VPC, and name the roles that can use it:

=== "Terraform"

	```hcl
	resource "aws_opensearch_domain" "logs" {
	  domain_name    = "logs"
	  engine_version = "OpenSearch_2.17"

	  cluster_config {
	    instance_type = "t3.small.search"
	  }

	  ebs_options {
	    ebs_enabled = true
	    volume_size = 20
	  }

	  vpc_options {
	    subnet_ids         = [aws_subnet.private_a.id]
	    security_group_ids = [aws_security_group.search.id]
	  }

	  encrypt_at_rest {
	    enabled = true
	  }

	  access_policies = jsonencode({
	    Version = "2012-10-17"
	    Statement = [{
	      Effect    = "Allow"
	      Principal = { AWS = "arn:aws:iam::111122223333:role/log-reader" }
	      Action    = "es:ESHttpGet"
	      Resource  = "arn:aws:es:eu-west-1:111122223333:domain/logs/*"
	    }]
	  })
	}
	```

=== "CloudFormation"

	```yaml
	Resources:
	  Logs:
	    Type: AWS::OpenSearchService::Domain
	    Properties:
	      DomainName: logs
	      EngineVersion: OpenSearch_2.17
	      ClusterConfig:
	        InstanceType: t3.small.search
	      EBSOptions:
	        EBSEnabled: true
	        VolumeSize: 20
	      VPCOptions:
	        SubnetIds:
	          - !Ref PrivateSubnetA
	        SecurityGroupIds:
	          - !GetAtt SearchSecurityGroup.GroupId
	      EncryptionAtRestOptions:
	        Enabled: true
	      AccessPolicies:
	        Version: "2012-10-17"
	        Statement:
	          - Effect: Allow
	            Principal:
	              AWS: arn:aws:iam::111122223333:role/log-reader
	            Action: es:ESHttpGet
	            Resource: arn:aws:es:eu-west-1:111122223333:domain/logs/*
	```

- A domain with a public endpoint cannot be moved into a VPC. Create a new domain in the VPC, copy the data with a snapshot, then delete the old one. In Terraform, adding `vpc_options` replaces the domain.
- Until the move, change the access policy first. It applies to the existing domain and closes the access.
- If the domain must keep a public endpoint, turn on fine-grained access control, or restrict the policy to roles and to the IP addresses that need it.
- Consider the data as disclosed. Check that the indices are complete and were not changed, and replace the credentials that the logs may contain.
