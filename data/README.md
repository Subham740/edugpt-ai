# EduGPT Local Data

All critical EduGPT data lives locally.

- `knowledge_base`: seed documents indexed on startup
- `documents`: uploaded files and classroom material
- `speech`: local audio, transcripts, and speech model outputs
- `vision`: whiteboard images, OCR outputs, and local vision artifacts
- `maps`: offline tiles, GIS layers, and local visualizations

Do not place secrets in public datasets. For production deployments, mount encrypted volumes and keep backups local unless optional sync is explicitly enabled.
