from rest_framework import viewsets, generics, status, permissions, serializers
from .models import *
from .serializers import *
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter, OrderingFilter
from rest_framework.response import Response
from rest_framework_simplejwt.views import TokenObtainPairView
from rest_framework_simplejwt.tokens import RefreshToken


class RegisterView(generics.CreateAPIView):
    serializer_class = UserProfileSerializers

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        user = serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)


class LoginView(TokenObtainPairView):
    serializer_class = LoginSerializer

    def post(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        try:
            serializer.is_valid(raise_exception=True)
        except Exception:
            return Response({"detail": "Неверные учетные данные"}, status=status.HTTP_401_UNAUTHORIZED)

        user = serializer.validated_data
        return Response(serializer.data, status=status.HTTP_200_OK)


class LogoutView(generics.GenericAPIView):
    serializer_class = serializers.Serializer  # ДОБАВЛЕНО для Swagger

    def post(self, request, *args, **kwargs):
        try:
            refresh_token = request.data["refresh"]
            token = RefreshToken(refresh_token)
            token.blacklist()
            return Response(status=status.HTTP_205_RESET_CONTENT)
        except Exception:
            return Response(status=status.HTTP_400_BAD_REQUEST)


class UserProfileListAPIView(generics.ListAPIView):
    serializer_class = UserProfileListSerializer

    def get_queryset(self):
        return UserProfile.objects.filter(id=self.request.user.id)


class UserProfileEditAPIView(generics.RetrieveUpdateDestroyAPIView):
    queryset = UserProfile.objects.all()
    serializer_class = UserProfileEditSerializer


class FollowingViewSet(viewsets.ModelViewSet):
    queryset = Following.objects.all()
    serializer_class = FollowingSerializer
    filter_backends = [DjangoFilterBackend, SearchFilter]
    search_fields = ['follower__username', 'following__username']


class HashTagViewSet(viewsets.ModelViewSet):
    queryset = HashTag.objects.all()
    serializer_class = HashTagSerializer
    filter_backends = [SearchFilter]
    search_fields = ['hashtag_name']


class PostListAPIView(generics.ListAPIView):
    queryset = Post.objects.all()
    serializer_class = PostListSerializer
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    search_fields = ['author__username', 'description']
    ordering_fields = ['created_date']
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]


class PostCreateAPIView(generics.CreateAPIView):
    queryset = Post.objects.all()
    serializer_class = PostCreateSerializer


class PostDetailAPIView(generics.RetrieveAPIView):
    queryset = Post.objects.all()
    serializer_class = PostDetailSerializer


class PostContentCreateAPIView(generics.CreateAPIView):
    queryset = PostContent.objects.all()
    serializer_class = PostContentCreateSerializer


class PostLikeCreateAPIView(generics.CreateAPIView):
    queryset = PostLike.objects.all()
    serializer_class = PostLikeCreateSerializer


class ReviewCreateAPIView(generics.CreateAPIView):
    queryset = Review.objects.all()
    serializer_class = ReviewCreateSerializer


class ReviewLikeCreateAPIView(generics.CreateAPIView):
    queryset = ReviewLike.objects.all()
    serializer_class = ReviewLikeCreateSerializer


class NotsListAPIView(generics.ListAPIView):
    queryset = Nots.objects.all()
    serializer_class = NotsListSerializer


class NotsCreateAPIView(generics.CreateAPIView):
    queryset = Nots.objects.all()
    serializer_class = NotsCreateSerializer


class StoriesListAPIView(generics.ListAPIView):
    queryset = Stories.objects.all()
    serializer_class = StoriesListSerializer
    filter_backends = [DjangoFilterBackend]
    filterset_fields = ['is_active']


class StoriesDetailAPIView(generics.RetrieveAPIView):
    queryset = Stories.objects.all()
    serializer_class = StoriesDetailSerializer


class StoriesCreateAPIView(generics.CreateAPIView):
    queryset = Stories.objects.all()
    serializer_class = StoriesCreateSerializer


class ArchiveViewSet(viewsets.ModelViewSet):
    queryset = Archive.objects.all()
    serializer_class = ArchiveSerializer


class ArchiveItemsViewSet(viewsets.ModelViewSet):
    queryset = ArchiveItems.objects.all()
    serializer_class = ArchiveItemsCreateSerializer