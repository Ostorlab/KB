Ask for a fixed version of the file, and verify its checksum with the `--checksum` option of `ADD`. The build fails when the content is not the expected one. Replace the value with the checksum of the file you reviewed:

```dockerfile
# syntax=docker/dockerfile:1
FROM eclipse-temurin:21-jre
ADD --checksum=sha256:<SHA256_OF_THE_REVIEWED_FILE> https://downloads.example.com/agent/2.8.1/agent.jar /opt/agent.jar
CMD ["java", "-javaagent:/opt/agent.jar", "-jar", "/app/app.jar"]
```

- The `--checksum` option requires version 1.6 or later of the Dockerfile syntax. The first line of the example selects a recent version.
- Another solution is to store the file with the source code or in an internal repository, and to add it with `COPY`. The build then does not depend on an external server.
- Always use HTTPS URLs.
