Turn on the encryption of the traffic, and accept nothing else:

=== "Terraform"

	```hcl
	resource "aws_elasticache_replication_group" "sessions" {
	  replication_group_id       = "sessions"
	  description                = "Sessions of the shop"
	  node_type                  = "cache.t4g.small"
	  transit_encryption_enabled = true
	  at_rest_encryption_enabled = true
	  user_group_ids             = [aws_elasticache_user_group.sessions.user_group_id]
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
	      client_broker = "TLS"
	      in_cluster    = true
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
	      TransitEncryptionEnabled: true
	      AtRestEncryptionEnabled: true
	      UserGroupIds:
	        - !Ref SessionsUserGroup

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
	          ClientBroker: TLS
	          InCluster: true
	```

**Change the clients first.** A client that does not use TLS cannot connect any more after this change. Read the plan before you apply it, because some services replace the resource.

- For an existing ElastiCache group, set `transit_encryption_mode` to `preferred` while you move the clients, then to `required`.
- For a database, change the parameter group. Set `rds.force_ssl` to `1` for RDS for PostgreSQL and SQL Server, `require_secure_transport` to `1` for RDS for MySQL and MariaDB, `require_ssl` to `true` for Redshift, and `tls` to `enabled` for DocumentDB.
- For DAX, set `cluster_endpoint_encryption_type` to `TLS`. For the EFS volume of an ECS task, set `transit_encryption` to `ENABLED`. For a database endpoint of the Database Migration Service, choose an `ssl_mode` other than `none`.
- Replace FTP with SFTP or FTPS, and `http://` with `https://` in the subscriptions, the integrations and the origins.
