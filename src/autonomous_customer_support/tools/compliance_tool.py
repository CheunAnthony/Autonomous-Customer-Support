import re
from typing import Tuple, List

class ComplianceTool:
    
    def mask_sensitive_data(self, text: str) -> Tuple[str, List[str]]:
        masked_fields = []

        # Mask emails
        if re.search(r"\b[\w\.-]+@[\w\.-]+\.\w+\b", text):
            text = re.sub(r"\b[\w\.-]+@[\w\.-]+\.\w+\b", "[MASKED_EMAIL]", text)
            masked_fields.append("email")

        # Mask phone numbers
        if re.search(r"\b\d{3}[-.\s]?\d{3}[-.\s]?\d{4}\b", text):
            text = re.sub(r"\b\d{3}[-.\s]?\d{3}[-.\s]?\d{4}\b", "[MASKED_PHONE]", text)
            masked_fields.append("phone")

        # Mask credit card-like patterns
        if re.search(r"\b\d{4}[-\s]?\d{4}[-\s]?\d{4}[-\s]?\d{4}\b", text):
            text = re.sub(r"\b\d{4}[-\s]?\d{4}[-\s]?\d{4}[-\s]?\d{4}\b", "[MASKED_CARD]", text)
            masked_fields.append("credit_card")
            return text, masked_fields

    def validate_pipeda(self, response_text: str) -> bool:
        # basic check (expand later)
        forbidden_terms = ["SIN", "social insurance", "credit card number"]
        return not any(term.lower() in response_text.lower() for term in forbidden_terms)