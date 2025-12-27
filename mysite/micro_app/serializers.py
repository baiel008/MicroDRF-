from rest_framework import serializers
from .models import *
from rest_framework_simplejwt.tokens import RefreshToken
from django.contrib.auth import authenticate


class UserProfileSerializers(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = ('username', 'email', 'password', 'first_name', 'last_name',
                  'age', 'phone_number', 'user_link', 'user_photo', 'bio',
                  'is_official', 'close_account')
        extra_kwargs = {'password': {'write_only': True}}

    def create(self, validated_data):
        user = UserProfile.objects.create_user(**validated_data)
        return user


class LoginSerializer(serializers.Serializer):
    username = serializers.CharField()
    password = serializers.CharField(write_only=True)

    def validate(self, data):
        user = authenticate(**data)
        if user and user.is_active:
            return user
        raise serializers.ValidationError("Неверные учетные данные")

    def to_representation(self, instance):
        refresh = RefreshToken.for_user(instance)
        return {
            'user': {
                'username': instance.username,
                'email': instance.email,
            },
            'access': str(refresh.access_token),
            'refresh': str(refresh),
        }


class UserProfileSimpleSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = ['username', 'user_photo']


class FollowingSerializer(serializers.ModelSerializer):
    follower = UserProfileSimpleSerializer(read_only=True)
    following = UserProfileSimpleSerializer(read_only=True)

    class Meta:
        model = Following
        fields = '__all__'


class HashTagSerializer(serializers.ModelSerializer):
    class Meta:
        model = HashTag
        fields = '__all__'


class PostContentSerializer(serializers.ModelSerializer):
    class Meta:
        model = PostContent
        fields = ['id', 'content']


class ReviewLikeCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = ReviewLike
        fields = '__all__'


class ReviewCreateSerializer(serializers.ModelSerializer):
    get_count_review_like = serializers.SerializerMethodField()
    user = UserProfileSimpleSerializer(read_only=True)

    class Meta:
        model = Review
        fields = ['id', 'user', 'get_count_review_like', 'comment', 'parent', 'created_date']

    def get_count_review_like(self, obj):
        return obj.get_count_review_like()


class PostLikeCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = PostLike
        fields = '__all__'


class PostListSerializer(serializers.ModelSerializer):
    author = UserProfileSimpleSerializer(read_only=True)
    post_content = PostContentSerializer(many=True, read_only=True)

    class Meta:
        model = Post
        fields = ['id', 'author', 'post_content', 'created_date']


class PostDetailSerializer(serializers.ModelSerializer):
    get_count_post_like = serializers.SerializerMethodField()
    get_count_comments = serializers.SerializerMethodField()
    post_review = ReviewCreateSerializer(many=True, read_only=True)
    post_content = PostContentSerializer(many=True, read_only=True)
    hashtag = HashTagSerializer(many=True, read_only=True)
    author = UserProfileSimpleSerializer(read_only=True)
    people = UserProfileSimpleSerializer(many=True, read_only=True)

    class Meta:
        model = Post
        fields = ['id', 'author', 'hashtag', 'description', 'people',
                  'post_content', 'get_count_post_like', 'get_count_comments',
                  'created_date', 'post_review']

    def get_count_post_like(self, obj):
        return obj.get_count_post_like()

    def get_count_comments(self, obj):
        return obj.get_count_comments()


class PostCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Post
        fields = '__all__'


class PostContentCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = PostContent
        fields = '__all__'


class NotsListSerializer(serializers.ModelSerializer):
    user = UserProfileSimpleSerializer(read_only=True)

    class Meta:
        model = Nots
        fields = ['id', 'user', 'description', 'music']


class NotsCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Nots
        fields = '__all__'


class StoriesListSerializer(serializers.ModelSerializer):
    user = UserProfileSimpleSerializer(read_only=True)

    class Meta:
        model = Stories
        fields = ['id', 'user', 'content', 'is_active', 'created_date']


class StoriesDetailSerializer(serializers.ModelSerializer):
    user = UserProfileSimpleSerializer(read_only=True)

    class Meta:
        model = Stories
        fields = ['id', 'user', 'content', 'is_active', 'created_date']


class StoriesCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Stories
        fields = '__all__'


class ArchiveItemsSerializer(serializers.ModelSerializer):
    stories = StoriesListSerializer(read_only=True)

    class Meta:
        model = ArchiveItems
        fields = ['id', 'stories', 'created_date']


class ArchiveSerializer(serializers.ModelSerializer):
    archive_items = ArchiveItemsSerializer(many=True, read_only=True)

    class Meta:
        model = Archive
        fields = ['id', 'user', 'archive_items']


class ArchiveItemsCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = ArchiveItems
        fields = '__all__'


class UserProfileListSerializer(serializers.ModelSerializer):
    count_following = serializers.SerializerMethodField()
    count_follower = serializers.SerializerMethodField()
    count_post = serializers.SerializerMethodField()
    post_author = PostDetailSerializer(many=True, read_only=True)

    class Meta:
        model = UserProfile
        fields = ['id', 'username', 'first_name', 'last_name', 'user_photo',
                  'bio', 'user_link', 'is_official', 'count_following',
                  'count_follower', 'count_post', 'post_author']

    def get_count_following(self, obj):
        return obj.get_count_following()

    def get_count_follower(self, obj):
        return obj.get_count_follower()

    def get_count_post(self, obj):
        return obj.get_count_post()


class UserProfileEditSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = '__all__'