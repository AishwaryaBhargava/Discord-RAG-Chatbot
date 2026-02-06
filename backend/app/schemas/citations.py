from pydantic import BaseModel

class Citation(BaseModel):
    source_file: str
    page_number: int
