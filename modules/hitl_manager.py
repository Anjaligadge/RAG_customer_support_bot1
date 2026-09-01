import json
import uuid


class HITLManager:
    def create_ticket(self, query):
        ticket_id = str(uuid.uuid4())[:8]

        ticket = {
            "ticket_id": ticket_id,
            "query": query,
            "status": "Pending"
        }

        try:
            with open("escalation_log.json", "r") as file:
                data = json.load(file)
        except:
            data = []

        data.append(ticket)

        with open("escalation_log.json", "w") as file:
            json.dump(data, file, indent=4)

        return f"Your issue has been escalated. Ticket ID: {ticket_id}"