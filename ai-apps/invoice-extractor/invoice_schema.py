INVOICE_SCHEMA = {
    "title": "Invoice",
    "type": "object",
    "properties": {
        "invoice_number": {
            "type": "string",
            "description": "The invoice's number or reference, as printed",
        },
        "invoice_date": {
            "type": ["string", "null"],
            "description": "The date it was issued, as YYYY-MM-DD",
        },
        "due_date": {
            "type": ["string", "null"],
            "description": "The date payment is due, as YYYY-MM-DD",
        },
        "vendor": {
            "type": "object",
            "description": "The business that issued the invoice",
            "properties": {
                "name": {
                    "type": "string",
                    "description": "Its legal or trading name",
                },
                "address": {
                    "type": ["string", "null"],
                    "description": "Its address, on one line",
                },
                "tax_id": {
                    "type": ["string", "null"],
                    "description": "Its tax or VAT number",
                },
            },
        },
        "customer": {
            "type": "object",
            "description": "The business or person billed",
            "properties": {
                "name": {"type": "string", "description": "Its name"},
                "address": {
                    "type": ["string", "null"],
                    "description": "Its billing address, on one line",
                },
            },
        },
        "currency": {
            "type": ["string", "null"],
            "description": "The currency's ISO code, such as USD",
        },
        "line_items": {
            "type": "array",
            "description": "Each billed line of the main table, in order",
            "items": {
                "type": "object",
                "properties": {
                    "description": {
                        "type": "string",
                        "description": "What was billed, as printed",
                    },
                    "quantity": {
                        "type": ["number", "null"],
                        "description": "How many",
                    },
                    "unit_price": {
                        "type": ["number", "null"],
                        "description": "The price of one",
                    },
                    "amount": {
                        "type": ["number", "null"],
                        "description": "The line's amount",
                    },
                },
            },
        },
        "subtotal": {
            "type": ["number", "null"],
            "description": "The total before tax",
        },
        "tax": {
            "type": ["number", "null"],
            "description": "The tax charged",
        },
        "total": {
            "type": ["number", "null"],
            "description": "The amount due",
        },
    },
    "required": ["invoice_number", "vendor", "line_items"],
}
