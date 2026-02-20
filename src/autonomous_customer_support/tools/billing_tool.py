from typing import Dict


class BillingTool:
    def get_latest_invoice(self, account_id: str) -> Dict:
        return {
            "account_id": account_id,
            "invoice_id": "INV-2026-001",
            "total_due": 135.50,
            "due_date": "2026-02-28",
            "charges": [
                {"type": "Mobility Plan", "amount": 85.00},
                {"type": "Internet Plan", "amount": 60.00},
                {"type": "Roaming Add-on", "amount": -9.50}
            ],
            "payment_status": "unpaid"
        }

    def check_refund_eligibility(self, issue_type: str) -> Dict:
        refundable = issue_type in ["duplicate_charge", "service_outage"]
        return {"eligible": refundable, "policy_reference": "BELL_REFUND_POLICY_V1"}
