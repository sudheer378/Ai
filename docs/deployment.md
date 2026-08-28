# Deployment

Production deployment is planned. Current run path is local Python development:

```bash
pip install -e '.[dev]'
pytest
```

Persistent storage, web serving, background workers, and secret management must be added before deployment.
