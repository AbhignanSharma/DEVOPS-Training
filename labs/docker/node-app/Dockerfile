# ── Dockerfile: Node.js Hello World ───────────────────────────────
# A Dockerfile is the "recipe" that builds an image. Read top to bottom.

# 1. Base image: start FROM an official, small Node.js image.
#    "alpine" is a tiny Linux distro — keeps the image small.
FROM node:20-alpine

# 2. Set the working directory inside the container.
WORKDIR /app

# 3. Copy dependency manifest first (better layer caching).
#    This app has no deps, but this is the standard pattern.
COPY package.json ./

# 4. Install dependencies (none here, but this is where they'd go).
RUN npm install --omit=dev

# 5. Copy the rest of the application source.
COPY . .

# 6. Document which port the app listens on.
EXPOSE 8080

# 7. The command that runs when the container starts.
CMD ["npm", "start"]
