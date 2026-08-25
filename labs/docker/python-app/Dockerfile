# ── Dockerfile: Python Hello World ────────────────────────────────
# A Dockerfile is the "recipe" that builds an image. Read top to bottom.

# 1. Base image: an official, small Python image ("slim" = trimmed down).
FROM python:3.12-slim

# 2. Working directory inside the container.
WORKDIR /app

# 3. Copy dependency manifest first (better layer caching).
COPY requirements.txt ./

# 4. Install dependencies (none here, but this is the standard step).
RUN pip install --no-cache-dir -r requirements.txt

# 5. Copy the rest of the application source.
COPY . .

# 6. Document the port the app listens on.
EXPOSE 8080

# 7. The command that runs when the container starts.
CMD ["python", "app.py"]
