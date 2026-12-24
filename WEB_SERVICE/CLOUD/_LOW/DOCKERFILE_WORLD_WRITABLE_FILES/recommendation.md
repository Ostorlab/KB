Keep the code owned by `root` and readable by the application. Give write access only to the directories where the application stores data, and only to its own user:

```dockerfile
FROM python:3.14-slim
RUN groupadd --gid 10001 app && useradd --uid 10001 --gid app --no-create-home app
COPY . /app
RUN chmod -R u=rwX,go=rX /app \
    && install -d -o app -g app -m 750 /app/data
USER 10001:10001
CMD ["python", "/app/main.py"]
```

- When the application fails with a permission error, find the file it needs and change the owner of this file, instead of opening the permissions to everyone.
- To make a script executable, use `chmod 755`, or `chmod +x`.
- When possible, run the container with a read-only file system, using `readOnlyRootFilesystem: true` in Kubernetes or `read_only: true` in Docker Compose, and mount a volume for the data.
