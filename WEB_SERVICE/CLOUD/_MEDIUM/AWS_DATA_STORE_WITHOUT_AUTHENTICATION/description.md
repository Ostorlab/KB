The data store does not ask its clients who they are. It has no password and does not check a signature, so **the network is the only protection**. Any machine and any application that can open a connection to it can read, change and delete all the data.

An attacker often reaches the internal network through something else, for example a vulnerability of a website, a stolen laptop with a VPN, or a badly configured server. With authentication, they still need a credential to read the data. Without it, the first compromised machine gives them everything.

The setting depends on the service:

- **Neptune** has no passwords. The authentication with IAM is the only one, and it is off by default.
- **ElastiCache** for Redis or Valkey accepts everyone when it has neither a token nor a group of users. A user can also exist without a password.
- **MemoryDB** accepts everyone with the access list `open-access`.
- **MSK** can accept clients without authentication next to the others.
- **OpenSearch** domains in a VPC accept requests without a signature when their policy names everyone and the domain has no users of its own.

The following configurations create a graph database and a cache that answer everyone:

=== "Terraform"

	```hcl
	resource "aws_neptune_cluster" "graph" {
	  cluster_identifier                  = "graph"
	  storage_encrypted                   = true
	  iam_database_authentication_enabled = false
	}

	resource "aws_elasticache_replication_group" "sessions" {
	  replication_group_id       = "sessions"
	  description                = "Sessions of the shop"
	  node_type                  = "cache.t4g.small"
	  transit_encryption_enabled = true
	}
	```

=== "CloudFormation"

	```yaml
	Resources:
	  Graph:
	    Type: AWS::Neptune::DBCluster
	    Properties:
	      DBClusterIdentifier: graph
	      StorageEncrypted: true
	      IamAuthEnabled: false

	  Sessions:
	    Type: AWS::ElastiCache::ReplicationGroup
	    Properties:
	      ReplicationGroupId: sessions
	      ReplicationGroupDescription: Sessions of the shop
	      Engine: redis
	      CacheNodeType: cache.t4g.small
	      TransitEncryptionEnabled: true
	```
