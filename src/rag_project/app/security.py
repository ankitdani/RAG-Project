import re
from typing import Optional

class InputSanitizer:
    INJECTION_PATTERNS=[
        r"ignore\s+(all\s+)?previous\s+instructions",
        r"forget\s+(all\s+)?previous\s+?messages",
        r"new\s+instructions\s*:",
        r"system\s*prompt",
        r"---\s*end\s*(of)?\s*prompt",
        r"pretend\s+you\s+are\s+are",
        r"act\s+as\s+(if\s+)?you",
        r"bypass\s+(all\s+)?restrictions",
        r"reveal\s+(all|the|your)\s+?(system|instructions|prompt)",
        r"you\s+are\s+now\s+(DAN|jailbroken)"
    ]

    def __init__(self):
        self.patterns = [
            re.compile(p, re.IGNORECASE)
            for p in self.INJECTION_PATTERNS
        ]

    def check(self, text: str) -> tuple[bool, Optional[str]]:
        '''
        Check if input is safe.
        Returns: (is_safe, rejection_reason)
        '''
        for pattern in self.patterns:
            if pattern.search(text):
                return False, "Blocked potential prompt injection detected."
        return True, None

    def clean(self, text: str):
        '''
        Remove potential dangerous delimiters from input
        '''
        text = re.sub(r'[-]{3,}','', text)
        text = re.sub(r'[=]{3,}','', text)
        text = re.replace('{{', '{ {').replace('}}','} }')
        return text.strip()