import logging
import time

logger = logging.getLogger("user_actions")

class ActionLogMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        start_time = time.time()

        response = self.get_response(request)

        duration = time.time() - start_time

        user = request.user if request.user.is_authenticated else None

        logger.info({
            "path": request.path,
            "method": request.method,
            "status": response.status_code,
            "user": str(user),
            "duration": duration,
        })

        return response