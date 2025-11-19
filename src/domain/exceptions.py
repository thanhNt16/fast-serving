class DomainError(Exception):
    """Base class for domain exceptions."""

    pass


class ModelNotLoadedError(DomainError):
    """Raised when the model is not loaded but inference is requested."""

    pass


class InvalidInputError(DomainError):
    """Raised when input data validation fails in the domain."""

    pass
