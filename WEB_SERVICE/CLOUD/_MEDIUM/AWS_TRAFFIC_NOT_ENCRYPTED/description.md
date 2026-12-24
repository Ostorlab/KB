Data that travels without **TLS** can be read and changed by anyone on its path: a machine of the same network that an attacker controls, a compromised router, or a provider between two networks. The passwords and the tokens of the clients travel with the data.

An AWS service can exchange data without TLS for three reasons:

- **It is off by default.** This is the case of the replication groups of ElastiCache, the endpoint of the DAX clusters, the EFS volumes of the ECS tasks, and the database endpoints of the Database Migration Service.
- **The code turns it off.** This is possible for MSK, MemoryDB, DocumentDB, OpenSearch and EMR. It is also possible with a database parameter: `rds.force_ssl` for RDS for PostgreSQL and SQL Server, `require_secure_transport` for RDS for MySQL and MariaDB, and `require_ssl` for Redshift. A Transfer server with the FTP protocol is in the same situation.
- **The code uses an address with `http://`.** An SNS subscription, an API Gateway integration or a CloudFront origin then sends the data in clear, often over the internet.

The following configurations create a Redis cache and a Kafka cluster that accept traffic without encryption:

=== "Terraform"

	```hcl
	resource "aws_elasticache_replication_group" "sessions" {
	  replication_group_id = "sessions"
	  description          = "Sessions of the shop"
	  node_type            = "cache.t4g.small"
	}

	resource "aws_msk_cluster" "events" {
	  cluster_name           = "events"
	  kafka_version          = "3.8.x"
	  number_of_broker_nodes = 3

	  broker_node_group_info {
	    instance_type   = "kafka.m7g.large"
	    client_subnets  = var.subnet_ids
	    security_groups = [aws_security_group.kafka.id]
	  }

	  encryption_info {
	    encryption_in_transit {
	      client_broker = "TLS_PLAINTEXT"
	    }
	  }
	}
	```

=== "CloudFormation"

	```yaml
	Resources:
	  Sessions:
	    Type: AWS::ElastiCache::ReplicationGroup
	    Properties:
	      ReplicationGroupId: sessions
	      ReplicationGroupDescription: Sessions of the shop
	      Engine: redis
	      CacheNodeType: cache.t4g.small

	  Events:
	    Type: AWS::MSK::Cluster
	    Properties:
	      ClusterName: events
	      KafkaVersion: 3.8.x
	      NumberOfBrokerNodes: 3
	      BrokerNodeGroupInfo:
	        InstanceType: kafka.m7g.large
	        ClientSubnets: !Ref SubnetIds
	      EncryptionInfo:
	        EncryptionInTransit:
	          ClientBroker: TLS_PLAINTEXT
	```
