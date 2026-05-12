$cuda = $false
$apple = $false
$jetson = $false

try {
  $nvidia = nvidia-smi --query-gpu=name --format=csv,noheader 2>$null
  if ($LASTEXITCODE -eq 0 -and $nvidia) {
    $cuda = $true
  }
} catch {}

if ($IsMacOS -and (uname -m) -match "arm64") {
  $apple = $true
}

if (Test-Path "/etc/nv_tegra_release") {
  $jetson = $true
}

[pscustomobject]@{
  cuda = $cuda
  apple_silicon = $apple
  jetson = $jetson
  cpu_fallback = $true
} | ConvertTo-Json
