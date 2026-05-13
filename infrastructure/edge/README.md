# EduGPT Edge Infrastructure

Use this folder for device-specific profiles.

- `raspberry-pi.env`: low-memory CPU profile
- `jetson.env`: CUDA/TensorRT profile
- `nuc.env`: classroom mini-server profile

The default Docker Compose stack remains the source of truth. Edge profiles should override model names, memory mode, and accelerator settings only.
