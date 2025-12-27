from django.db import models
from django.contrib.auth.models import AbstractUser
from phonenumber_field.modelfields import PhoneNumberField
from django.core.validators import MinValueValidator, MaxValueValidator
from rest_framework.exceptions import ValidationError


class UserProfile(AbstractUser):
    phone_number = PhoneNumberField(null=True, blank=True)
    bio = models.TextField(null=True, blank=True)
    age = models.PositiveIntegerField(validators=[MinValueValidator(16),
                                                  MaxValueValidator(90)], null=True, blank=True)
    user_photo = models.ImageField(upload_to='user_photo/', null=True, blank=True)
    user_link = models.URLField(null=True, blank=True)
    is_official = models.BooleanField(default=False)
    close_account = models.BooleanField(default=False)
    date_registered = models.DateTimeField(auto_now_add=True)

    def get_count_following(self):
        people = self.user_following.all()
        if people.exists():
            return people.count()
        return 0

    def get_count_follower(self):
        people = self.user_follower.all()
        if people.exists():
            return people.count()
        return 0

    def get_count_post(self):
        posts = self.post_author.all()
        if posts.exists():
            return posts.count()
        return 0

    def __str__(self):
        return f'{self.first_name}, {self.last_name}, {self.username}'


class Following(models.Model):
    follower = models.ForeignKey(UserProfile, on_delete=models.CASCADE, related_name='user_follower')
    following = models.ForeignKey(UserProfile, on_delete=models.CASCADE, related_name='user_following')
    created_date = models.DateTimeField(auto_now_add=True)

    def clean(self):
        super().clean()
        if not self.follower and not self.following:
            raise ValidationError('Выберите как минимум один из вариантов (подписчик, подписавшийся)!')
        if self.follower == self.following:
            raise ValidationError('Ты не можешь следовать за самим собой!')

    class Meta:
        unique_together = ('follower', 'following')

    def __str__(self):
        return f'{self.follower}, {self.following}'


class HashTag(models.Model):
    hashtag_name = models.CharField(max_length=100, unique=True)

    def __str__(self):
        return self.hashtag_name


class Post(models.Model):
    author = models.ForeignKey(UserProfile, on_delete=models.CASCADE, related_name='post_author')
    hashtag = models.ManyToManyField(HashTag, blank=True)
    description = models.TextField(null=True, blank=True)
    people = models.ManyToManyField(UserProfile, related_name='tagged_in_posts', blank=True)
    created_date = models.DateTimeField(auto_now_add=True)  # ИСПРАВЛЕНО: было created_add

    def get_count_post_like(self):
        likes = self.post_like.all()
        if likes.exists():
            return likes.count()
        return 0

    def get_count_comments(self):
        comments = self.post_review.all()
        if comments.exists():
            return comments.count()
        return 0

    def __str__(self):
        return f'Post by {self.author} at {self.created_date}'


class PostContent(models.Model):
    post = models.ForeignKey(Post, on_delete=models.CASCADE, related_name='post_content')
    content = models.FileField(upload_to='post_content/')
    created_date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'Content for {self.post}'


class PostLike(models.Model):
    user = models.ForeignKey(UserProfile, on_delete=models.CASCADE)
    post = models.ForeignKey(Post, on_delete=models.CASCADE, related_name='post_like')
    like = models.BooleanField(default=False)
    created_date = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('user', 'post')

    def __str__(self):
        return f'{self.user} liked {self.post}'


class Review(models.Model):
    user = models.ForeignKey(UserProfile, on_delete=models.CASCADE)
    post = models.ForeignKey(Post, on_delete=models.CASCADE, related_name='post_review')
    comment = models.TextField()
    parent = models.ForeignKey('self', null=True, blank=True, on_delete=models.CASCADE, related_name='replies')
    created_date = models.DateTimeField(auto_now_add=True)

    def get_count_review_like(self):
        likes = self.review_like.all()
        if likes.exists():
            return likes.count()
        return 0

    def __str__(self):
        return f'Review by {self.user} on {self.post}'


class ReviewLike(models.Model):
    user = models.ForeignKey(UserProfile, on_delete=models.CASCADE)
    review = models.ForeignKey(Review, on_delete=models.CASCADE, related_name='review_like')
    like = models.BooleanField(default=False)
    created_date = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('user', 'review')

    def __str__(self):
        return f'{self.user} liked review'


class Nots(models.Model):
    user = models.OneToOneField(UserProfile, on_delete=models.CASCADE, related_name='user_nots')
    music = models.FileField(upload_to='nots_music/', null=True, blank=True)
    description = models.TextField(null=True, blank=True)
    created_date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'Nots by {self.user}'


class Stories(models.Model):
    user = models.ForeignKey(UserProfile, on_delete=models.CASCADE, related_name='user_stories')
    content = models.FileField(upload_to='stories_content/')
    is_active = models.BooleanField(default=True)
    created_date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'Story by {self.user}'


class Archive(models.Model):
    user = models.OneToOneField(UserProfile, on_delete=models.CASCADE, related_name='user_archive')
    created_date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'Archive of {self.user}'


class ArchiveItems(models.Model):
    archive = models.ForeignKey(Archive, on_delete=models.CASCADE, related_name='archive_items')
    stories = models.ForeignKey(Stories, on_delete=models.CASCADE)
    created_date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'Archived story in {self.archive}'