from typing import TypedDict, Optional

class CodeState(TypedDict):
    requirement: str
    pseudo_code: Optional[str]
    approved: Optional[bool]
    python_code: Optional[str]
