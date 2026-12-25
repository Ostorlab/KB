The configuration starts a database or an administration tool with **its authentication turned off**. This is a common setting for a test on one machine, and it is dangerous everywhere else.

Everyone who can reach the port has all the rights on the service. In a cluster, this includes every other Pod, so one compromised application is enough. With Docker Compose, a published port listens on every address of the host, and Docker opens it in the firewall of the host by itself.

An attacker who reaches the service can:

- Read, change or delete all the data of a database.
- Run commands on the machine, when the service allows it. A Docker daemon and a Jupyter server give this directly, and most databases have a function that leads to it.
- Use the credentials that an administration tool keeps for other systems.

The following configurations start PostgreSQL without a password, or let every client into Redis, PostgreSQL and Docker by the configuration file of the server:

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
	            - name: POSTGRES_HOST_AUTH_METHOD
	              value: trust
	```

=== "Docker Compose"

	```yaml
	services:
	  database:
	    image: postgres:17
	    environment:
	      POSTGRES_HOST_AUTH_METHOD: trust
	    ports:
	      - "5432:5432"
	```

=== "redis.conf"

	```text
	bind 0.0.0.0
	port 6379
	protected-mode no
	```

=== "pg_hba.conf"

	```text
	# TYPE  DATABASE  USER  ADDRESS      METHOD
	local   all       all                peer
	host    all       all   0.0.0.0/0    trust
	```

=== "daemon.json"

	```json
	{
	  "hosts": [
	    "unix:///var/run/docker.sock",
	    "tcp://0.0.0.0:2375"
	  ]
	}
	```
