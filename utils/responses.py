def generate_response(category):

    responses = {
        "Technical issue":
        """
Dear Customer,

Thank you for contacting us.

We understand that you are facing a technical issue.
Our technical support team is reviewing your request and will assist you shortly.

Regards,
SmartDesk AI Support Team
        """,

        "Billing inquiry":
        """
Dear Customer,

Thank you for contacting us.

We have received your billing inquiry.
Our billing team will review the details and get back to you as soon as possible.

Regards,
SmartDesk AI Support Team
        """,

        "Refund request":
        """
Dear Customer,

Thank you for contacting us.

Your refund request has been successfully recorded.
Our team will verify the request and initiate the refund process.

Regards,
SmartDesk AI Support Team
        """,

        "Cancellation request":
        """
Dear Customer,

Thank you for contacting us.

We have received your cancellation request.
Our support team will process it and notify you shortly.

Regards,
SmartDesk AI Support Team
        """,

        "Product inquiry":
        """
Dear Customer,

Thank you for contacting us.

We have received your product inquiry.
Our product specialists will provide assistance shortly.

Regards,
SmartDesk AI Support Team
        """
    }

    return responses.get(
        category,
        """
Dear Customer,

Thank you for contacting us.

Your request has been received and our support team will review it shortly.

Regards,
SmartDesk AI Support Team
        """
    )