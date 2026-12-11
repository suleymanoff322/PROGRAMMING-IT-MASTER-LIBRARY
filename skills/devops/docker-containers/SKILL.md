---
name: docker-containers
description: Docker and Containers: practical, safe engineering guidance and defensive best practices.
---

# Docker and Containers

Inspect the existing Dockerfile, Compose configuration, base image, and deployment environment. Prefer small trusted base images, pinned versions or digests where appropriate, multi-stage builds, non-root users, minimal runtime packages, and explicit health checks. Never bake secrets into images or build arguments. Use .dockerignore, scan dependencies/images, constrain container capabilities, and persist only required data. Explain volume and network effects before changes. Do not run unknown container images without review.
