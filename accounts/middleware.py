from django.shortcuts import redirect
from django.conf import settings
import re

class LoginRequiredMiddleware:
    """
    Middleware that requires a user to be authenticated to view any page other
    than the login, verify-otp, and admin routes.
    """
    def __init__(self, get_response):
        self.get_response = get_response
        self.exempt_urls = [re.compile(settings.LOGIN_URL.lstrip('/'))]
        if hasattr(settings, 'LOGIN_EXEMPT_URLS'):
            self.exempt_urls += [re.compile(url) for url in settings.LOGIN_EXEMPT_URLS]

    def __call__(self, request):
        response = self.get_response(request)
        return response

    def process_view(self, request, view_func, view_args, view_kwargs):
        assert hasattr(request, 'user')
        path = request.path_info.lstrip('/')
        
        # Don't check for auth on exempt urls
        url_is_exempt = any(url.match(path) for url in self.exempt_urls)

        if not request.user.is_authenticated and not url_is_exempt:
            return redirect(settings.LOGIN_URL)
