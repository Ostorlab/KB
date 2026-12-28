**Move to a version that still gets security fixes**, then build the image again and deploy it. The page in the finding lists the current versions of the product:

=== "Dockerfile"

	```dockerfile
	FROM python:3.14-slim-trixie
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
	          image: postgres:18.4
	```

=== "Docker Compose"

	```yaml
	services:
	  orders-db:
	    image: postgres:18.4
	```

- **Build the images regularly**, also when your code does not change. The fixes of a supported version only arrive with a new build that takes the current base image, for example with `docker build --pull`. Dependabot and Renovate can propose the new versions of the base images.
- **Test the new version first.** A new major version of a language can remove functions that the application uses.
- **For a database, read its upgrade guide and make a backup before the change.** A new major version of PostgreSQL, for example, can't read the files of the old one: use `pg_upgrade`, or export the data and import it again.
- Replace the `openjdk` image, which its publisher has retired, by another one, such as `eclipse-temurin` or `amazoncorretto`.
- When you can't move yet, some publishers sell fixes for older versions, such as Ubuntu Pro for the LTS versions of Ubuntu. Until then, let only the services that need this container reach it.
