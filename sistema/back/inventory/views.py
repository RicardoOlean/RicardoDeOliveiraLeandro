from django.contrib.auth.models import User
from rest_framework import permissions, viewsets
from rest_framework.views import APIView
from rest_framework.response import Response
try:
    from rest_framework_simplejwt.views import TokenObtainPairView
except Exception:
    TokenObtainPairView = None
    from rest_framework import status
    class TokenObtainPairView(APIView):
        def post(self, request, *args, **kwargs):
            return Response({'detail': 'JWT not available in this environment.'}, status=status.HTTP_501_NOT_IMPLEMENTED)

from .models import Product, StockMovement
from .serializers import ProductSerializer, StockMovementSerializer, UserSerializer


class ProductViewSet(viewsets.ModelViewSet):
    serializer_class = ProductSerializer
    queryset = Product.objects.all()

    def get_queryset(self):
        queryset = super().get_queryset()
        term = self.request.query_params.get('search', '').strip()

        if term:
            queryset = queryset.filter(name__icontains=term)

        return queryset.order_by('name')


class StockMovementViewSet(viewsets.ReadOnlyModelViewSet):
    serializer_class = StockMovementSerializer
    queryset = StockMovement.objects.select_related('product', 'responsible').all()


class StockMovementCreateView(APIView):
    def post(self, request):
        serializer = StockMovementSerializer(data=request.data, context={'request': request})
        serializer.is_valid(raise_exception=True)
        movement = serializer.save()
        response_serializer = StockMovementSerializer(movement)
        warning = None

        if movement.product.quantity < movement.product.minimum_stock:
            warning = f'O produto {movement.product.name} ficou abaixo do estoque mínimo configurado.'

        return Response({'movement': response_serializer.data, 'warning': warning}, status=201)


class MeView(APIView):
    def get(self, request):
        return Response(UserSerializer(request.user).data)


class RegisterView(APIView):
    permission_classes = [permissions.AllowAny]

    def post(self, request):
        username = request.data.get('username', '').strip()
        password = request.data.get('password', '')
        first_name = request.data.get('first_name', '').strip()
        last_name = request.data.get('last_name', '').strip()

        if not username or not password:
            return Response({'detail': 'Usuário e senha são obrigatórios.'}, status=400)

        if User.objects.filter(username=username).exists():
            return Response({'detail': 'Já existe um usuário com esse nome.'}, status=400)

        user = User.objects.create_user(
            username=username,
            password=password,
            first_name=first_name,
            last_name=last_name,
        )
        return Response(UserSerializer(user).data, status=201)


class CustomTokenObtainPairView(TokenObtainPairView):
    permission_classes = [permissions.AllowAny]
