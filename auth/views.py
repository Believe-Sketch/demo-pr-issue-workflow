"""
Authentication views using JWT.
"""

from rest_framework import status
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView
from .serializers import RegisterSerializer


class RegisterView(APIView):
    """Register new user and return JWT tokens."""
    permission_classes = []

    def post(self, request):
        serializer = RegisterSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        user = serializer.save()
        return Response(
            serializer.data,
            status=status.HTTP_201_CREATED
        )


class LoginView(TokenObtainPairView):
    """Login with email/password, return JWT pair."""
    pass


class RefreshView(TokenRefreshView):
    """Refresh an expired access token."""
    pass
