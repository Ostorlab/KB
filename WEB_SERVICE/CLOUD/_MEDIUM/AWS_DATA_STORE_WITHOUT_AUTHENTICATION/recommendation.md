Ask every client for a credential:

=== "Terraform"

	```hcl
	resource "aws_neptune_cluster" "graph" {
	  cluster_identifier                  = "graph"
	  storage_encrypted                   = true
	  iam_database_authentication_enabled = true
	}

	resource "aws_elasticache_replication_group" "sessions" {
	  replication_group_id       = "sessions"
	  description                = "Sessions of the shop"
	  node_type                  = "cache.t4g.small"
	  transit_encryption_enabled = true
	  at_rest_encryption_enabled = true
	  user_group_ids             = [aws_elasticache_user_group.sessions.user_group_id]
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
	      IamAuthEnabled: true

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
	```

**Change the clients first.** After this change, the data store refuses the clients that do not send a credential.

- Prefer the authentication with IAM when the service has it. There is no password to store or to rotate.
- In ElastiCache, a token or a group of users needs the encryption of the traffic. Give each application its own user, with only the commands and the keys that it needs.
- In MemoryDB, create an access list with your users and use it in place of `open-access`.
- In MSK, set `unauthenticated` to `false` once all the clients use IAM, SCRAM or a certificate.
- In OpenSearch, turn on the fine-grained access control, or name the roles of your applications in the policy.
- Keep the security groups. They must accept only the machines that need the data store.
