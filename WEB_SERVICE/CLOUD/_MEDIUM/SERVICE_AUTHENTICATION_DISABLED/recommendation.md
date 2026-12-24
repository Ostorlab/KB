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

- An existing database keeps its old settings after the change of the variable. For PostgreSQL, also edit `pg_hba.conf` in the data directory, and set a password on each role.
- On a development machine, publish the port only for the machine itself: `127.0.0.1:5432:5432`.
- Do not count on the network alone. Add a network policy or a firewall rule in addition to the authentication.
- If the port was reachable from another network, consider that the data was read, and check it for changes.
