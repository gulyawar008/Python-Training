class LibraryError(Exception):
    pass


class AuthError(LibraryError):
    pass


class UnauthorizedError(LibraryError):
    pass


class ValidationError(LibraryError):
    pass


class BookNotFoundError(LibraryError):
    pass


class UserNotFoundError(LibraryError):
    pass


class BookAlreadyIssuedError(LibraryError):
    pass


class OutOfStockError(LibraryError):
    pass


class BorrowLimitError(LibraryError):
    pass


class StorageError(LibraryError):
    pass
