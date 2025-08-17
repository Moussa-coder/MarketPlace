from rest_framework.views import APIView
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response

# ✅ Ajout pour CSRF
from django.views.decorators.csrf import ensure_csrf_cookie
from django.utils.decorators import method_decorator


class MeView(APIView):
    """
    Retourne les informations du profil utilisateur connecté.
    Nécessite un token JWT valide.
    """
    permission_classes = [IsAuthenticated]

    def get(self, request):
        user = request.user
        return Response({
            'email': user.email,
            'first_name': user.first_name,
            'last_name': user.last_name,
            'date_joined': user.date_joined,
        })


class CsrfCookieView(APIView):
    """
    Renvoie un cookie CSRF via le header Set-Cookie.
    À appeler en premier depuis le frontend pour sécuriser les requêtes POST.
    """
    permission_classes = []

    @method_decorator(ensure_csrf_cookie)
    def get(self, request):
        return Response({ "detail": "CSRF cookie set" })
