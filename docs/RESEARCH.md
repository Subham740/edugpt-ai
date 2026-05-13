# EduGPT Research Features

EduGPT is structured for research lab extension.

Planned local modules:

- LoRA and QLoRA fine-tuning with PyTorch, Transformers, and PEFT
- Continual learning experiments on approved local datasets
- Federated learning across trusted school or lab nodes
- MLflow local experiment tracking
- Weights & Biases offline mode exports
- Dataset versioning with local manifests
- Evaluation pipelines for tutoring quality, retrieval quality, and model latency

Research rules:

- Keep datasets local unless an approved export workflow is enabled.
- Track model, prompt, dataset, and hardware versions.
- Record evaluation outputs in local audit and experiment stores.
