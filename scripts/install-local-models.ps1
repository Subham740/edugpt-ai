param(
  [string[]]$Models = @("llama3.1:8b-instruct-q4_K_M", "nomic-embed-text")
)

$ErrorActionPreference = "Stop"

foreach ($Model in $Models) {
  Write-Host "Loading local Ollama model: $Model"
  docker exec agrisense-ai-ollama-1 ollama pull $Model
}

Write-Host "Model installation complete. For air-gapped machines, copy models/ollama into the offline bundle."
