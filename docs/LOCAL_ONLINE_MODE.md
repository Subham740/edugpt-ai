# EduGPT Offline and Optional Online Mode

EduGPT is offline-first. Cloud and internet access are optional.

## Offline Mode

Default:

```env
ENABLE_EXTERNAL_SYNC=false
```

Capabilities remain local:

- tutoring
- RAG
- model inference
- agents
- student memory
- exams
- LMS
- coding lab
- whiteboard
- monitoring

## Optional Online Mode

Optional:

```env
ENABLE_EXTERNAL_SYNC=true
```

Online mode may download or mirror approved public resources into local cache. Runtime features must continue reading from local cache and must survive network loss.

Do not add mandatory cloud inference.
