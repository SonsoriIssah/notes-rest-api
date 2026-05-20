from rest_framework.views import exception_handler
from rest_framework.response import Response


def custom_exception_handler(exc, context):
    response = exception_handler(exc, context)

    if response is not None:
        error_message = ""

        if isinstance(response.data, dict):
            if "detail" in response.data:
                error_message = str(response.data["detail"])
            else:
                error_message = str(response.data)
        else:
            error_message = str(response.data)

        response.data = {
            "error": error_message,
            "status": response.status_code
        }

    return response