The container image holds a version of a product that gets **no security fixes any more**. The finding names the product, the last day with security fixes, and the page of its publisher that gives this day.

Researchers still find vulnerabilities in the code of these versions, and the publisher only fixes them in the newer ones. A new build of the image does not help, because there is no fixed package to install. The notes of a newer version also tell an attacker which vulnerability to try on the old one.

What an attacker can do depends on the vulnerability. They can stop the application, read its memory, or run code in the container.

The version can be the one of:

- **The operating system**, such as Debian 10 or Alpine Linux 3.15. The application uses its libraries, for example OpenSSL for its encrypted connections.
- **The language**, such as Python 3.8 or Node.js 16, whose standard library reads the requests that come from the network.
- **The database**, such as PostgreSQL 12 or MongoDB 4.4.

The following configurations use such versions:

=== "Dockerfile"

	```dockerfile
	FROM python:3.8-slim-buster
	COPY . /app
	RUN pip install --no-cache-dir /app
	CMD ["python", "-m", "shop"]
	```

=== "Kubernetes"

	```yaml
	apiVersion: apps/v1
	kind: StatefulSet
	metadata:
	  name: orders-db
	spec:
	  serviceName: orders-db
	  selector:
	    matchLabels:
	      app: orders-db
	  template:
	    metadata:
	      labels:
	        app: orders-db
	    spec:
	      containers:
	        - name: postgres
	          image: postgres:12.4
	```

=== "Docker Compose"

	```yaml
	services:
	  orders-db:
	    image: postgres:12.4
	```

In a Dockerfile with several stages, only the last stage counts, with the stages that it starts from. The other stages are not in the final image. Go is an exception: a Go program contains the standard library of the version that built it.
