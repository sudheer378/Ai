from enum import StrEnum


class ImplementationStatus(StrEnum):
    IMPLEMENTED = "implemented"
    PARTIALLY_IMPLEMENTED = "partially_implemented"
    STUBBED = "stubbed"
    PLANNED = "planned"
    REQUIRES_EXTERNAL_API = "requires_external_api"
    REQUIRES_CREDENTIALS = "requires_credentials"
    REQUIRES_MODEL_OR_PROVIDER = "requires_model_or_provider"
    REQUIRES_OWNER_APPROVAL = "requires_owner_approval"
