# Image System

The image engine exposes a provider-independent `generate` interface. Without configured providers and models, it returns `requires_model_or_provider` rather than pretending generation succeeded.
