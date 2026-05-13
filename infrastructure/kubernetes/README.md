# EduGPT Kubernetes

Kubernetes is optional. Use it only when a school, enterprise, or research lab already has a private cluster.

Keep deployments local-first:

- No mandatory public image pulls after installation.
- Use a private registry or preloaded images.
- Mount local models and data as persistent volumes.
- Disable internet sync by default.
