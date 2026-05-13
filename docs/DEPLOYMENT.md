# EduGPT Deployment Guide

## Localhost

```powershell
copy .env.example .env
docker-compose up --build
```

Open `http://localhost:3000`.

## CUDA

```powershell
docker-compose -f docker-compose.yml -f docker-compose.cuda.yml up --build
```

The CUDA overlay reserves one NVIDIA GPU for Ollama.

## Private LAN

Run the stack on a local server and expose ports `3000`, `8080`, and optionally `11434` inside the trusted network. Keep external sync disabled unless the institution approves it.

## Kubernetes Optional

The repository keeps Docker Compose as the default because it is simpler for air-gapped sites. Kubernetes manifests can be added under `infrastructure/kubernetes` for labs and enterprises that already run a private cluster.

## Local HTTPS

Place local certificates under `infrastructure/security/certs` and terminate TLS at NGINX, Traefik, or an intranet reverse proxy.
