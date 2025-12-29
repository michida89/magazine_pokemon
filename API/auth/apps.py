from django.apps import AppConfig


class AuthConfig(AppConfig):
    name = 'API.auth'   
    label = 'apiauth'  # Avoid conflict with built-in 'auth'
