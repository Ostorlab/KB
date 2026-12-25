Turn the authentication on, and keep the password in a secret:

=== "Kubernetes"

	```yaml
	apiVersion: apps/v1
	kind: StatefulSet
	metadata:
	  name: shop-database
	spec:
	  serviceName: shop-database
	  selector:
	    matchLabels:
	      app: shop-database
	  template:
	    metadata:
	      labels:
	        app: shop-database
	    spec:
	      containers:
	        - name: postgres
	          image: postgres:17
	          env:
	            - name: POSTGRES_PASSWORD
	              valueFrom:
	                secretKeyRef:
	                  name: shop-database
	                  key: password
	```

=== "Docker Compose"

	```yaml
	services:
	  database:
	    image: postgres:17
	    environment:
	      POSTGRES_PASSWORD_FILE: /run/secrets/database_password
	    secrets:
	      - database_password
	    ports:
	      - "127.0.0.1:5432:5432"

	secrets:
	  database_password:
	    file: ./database_password.txt
	```

=== "redis.conf"

	```text
	bind 0.0.0.0
	port 6379
	protected-mode yes
	aclfile /etc/redis/users.acl
	```

=== "pg_hba.conf"

	```text
	# TYPE  DATABASE  USER  ADDRESS      METHOD
	local   all       all                peer
	hostssl shop      shop  10.0.0.0/16  scram-sha-256
	```

=== "daemon.json"

	```json
	{
	  "hosts": [
	    "unix:///var/run/docker.sock",
	    "tcp://0.0.0.0:2376"
	  ],
	  "tlsverify": true,
	  "tlscacert": "/etc/docker/ca.pem",
	  "tlscert": "/etc/docker/server-cert.pem",
	  "tlskey": "/etc/docker/server-key.pem"
	}
	```

- An existing database keeps its old settings after the change of the variable. For PostgreSQL, also edit `pg_hba.conf` in the data directory, and set a password on each role.
- In `pg_hba.conf`, the first line that fits a client decides, so a line with `trust` before the others makes them useless. Name the network of the application, not every address.
- Docker gives the rights of `root` on the host to each client of its socket. When you do not need the network, remove the `tcp://` line. When you need it, use `tlsverify`: the setting `tls` alone does not check the clients.
- On a development machine, publish the port only for the machine itself: `127.0.0.1:5432:5432`.
- Do not count on the network alone. Add a network policy or a firewall rule in addition to the authentication.
- If the port was reachable from another network, consider that the data was read, and check it for changes.
