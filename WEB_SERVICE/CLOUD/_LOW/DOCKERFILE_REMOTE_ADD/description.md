The `ADD` instruction of a Dockerfile can download a file from a URL and place it in the image. **Without a checksum, nothing verifies the content of this file.**

The image then depends on what the remote server returns on the day of the build. If an attacker takes control of the server, or of the connection when the URL uses plain HTTP, they can replace the file with a malicious one. When the file is a program, a library or a configuration file, the attacker can run code in every container started from the image. Even without an attacker, the same Dockerfile can produce two different images.

The following Dockerfile adds a remote file without verifying it:

```dockerfile
FROM eclipse-temurin:21-jre
ADD https://downloads.example.com/agent/agent.jar /opt/agent.jar
CMD ["java", "-javaagent:/opt/agent.jar", "-jar", "/app/app.jar"]
```
