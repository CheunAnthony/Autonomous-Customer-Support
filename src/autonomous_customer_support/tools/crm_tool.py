from typing import Dict

class CRMTool:
    def get_customer_profile(self, account_id: str) -> Dict:
        return {
            "account_id": account_id,
            "customer_name": "REDACTED",
            "active_services": ["Bell Mobility", "Fibe Internet"],
            "plan": "Unlimited 50GB 5G",
            "internet_package": "Fibe 1.5 Gbps",
            "account_status": "active",
            "recent_tickets": [
                {"ticket_id": "TCK123", "issue": "Slow internet", "status": "resolved"}
            ]
        }
