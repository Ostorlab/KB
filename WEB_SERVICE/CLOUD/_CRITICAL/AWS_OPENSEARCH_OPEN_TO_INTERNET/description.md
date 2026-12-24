An OpenSearch domain is protected by three things: its network, its **access policy**, and its own users. This domain has none of them. It is not in a VPC, so its address is public. Its access policy allows the principal `*`, so requests do not need an AWS signature. Fine-grained access control is off, so the domain does not ask for a user and a password.

Anyone who finds the address can use the API of the domain with a simple HTTP request. An attacker can read every index, which often contains logs, customer records or search data. If the policy also allows writing, they can change the data, or delete it and ask for a ransom. Search engines for connected devices list open domains, and automated tools find them quickly.

The following configurations create a domain that is open to everyone:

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

	  access_policies = jsonencode({
	    Version = "2012-10-17"
	    Statement = [{
	      Effect    = "Allow"
	      Principal = { AWS = "*" }
	      Action    = "es:*"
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
	      AccessPolicies:
	        Version: "2012-10-17"
	        Statement:
	          - Effect: Allow
	            Principal:
	              AWS: "*"
	            Action: es:*
	            Resource: arn:aws:es:eu-west-1:111122223333:domain/logs/*
	```
