The Dockerfile sets permissions such as `777`, which allow **every user to read, change and execute** the files. This is often done to fix a permission error quickly.

Running the application as a user without special rights is meant to limit what an attacker can do after exploiting it. World-writable files remove part of this protection. An attacker with code execution in the container, even as the least privileged user, can replace the code or the configuration of the application. If a process with more privileges later runs or reads one of these files, the attacker also gains its rights.

The following Dockerfile makes the whole application writable by every user:

```dockerfile
FROM python:3.14-slim
COPY . /app
RUN chmod -R 777 /app
USER 10001
CMD ["python", "/app/main.py"]
```
