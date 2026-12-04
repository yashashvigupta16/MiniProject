
class ResumeParsingError(Exception):
    """Base exception for resume parsing errors."""
    pass


class InvalidFileError(ResumeParsingError):
    """Raised when the uploaded file is invalid or unsupported."""
    pass


class EmptyResumeError(ResumeParsingError):
    """Raised when the document contains no usable content."""
    pass


class OCRRequiredError(ResumeParsingError):
    """Raised when a PDF appears to be scanned and requires OCR."""
    pass
