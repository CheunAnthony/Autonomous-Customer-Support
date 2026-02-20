import uuid
from typing import Dict

class TicketingTool:

    def create_ticket(self,account_id:str,issue_summary:str,priority:str="medium"):
        ticket_id = f"TCK-{uuid.uuid4().hex[:8].upper()}"
        return {
            "ticket_id":ticket_id,
            "account_id":account_id,
            "summary":issue_summary,
            "priority":priority,
            "status":"open"
        }