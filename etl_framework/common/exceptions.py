class ETLException(Exception):
    pass


class MissingFileException(ETLException):
    pass


class ValidationException(ETLException):
    pass


class AuditException(ETLException):
    pass


class CatalogException(ETLException):
    pass