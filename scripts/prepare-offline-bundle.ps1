param(
  [string]$BundleDir = "offline-bundle"
)

$ErrorActionPreference = "Stop"

New-Item -ItemType Directory -Force -Path $BundleDir, "$BundleDir\images", "$BundleDir\models", "$BundleDir\data" | Out-Null

docker compose build
docker pull ollama/ollama:latest
docker pull postgres:16-alpine
docker pull mongo:7
docker pull chromadb/chroma:latest

docker save `
  agrisense-ai-api `
  agrisense-ai-web `
  ollama/ollama:latest `
  postgres:16-alpine `
  mongo:7 `
  chromadb/chroma:latest `
  -o "$BundleDir\images\agrisense-images.tar"

Copy-Item -Recurse -Force .\models "$BundleDir\models"
Copy-Item -Recurse -Force .\data "$BundleDir\data"
Copy-Item -Force .env.example "$BundleDir\.env.example"
Copy-Item -Force docker-compose.yml "$BundleDir\docker-compose.yml"

Write-Host "Offline bundle prepared at $BundleDir"
