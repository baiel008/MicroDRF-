from django.contrib import admin
from .models import *


class PostContentInline(admin.TabularInline):
    model = PostContent
    extra = 1
    fields = ['content']


class PostLikeInline(admin.TabularInline):
    model = PostLike
    extra = 0
    readonly_fields = ['user', 'like', 'created_date']
    can_delete = False


class ReviewInline(admin.TabularInline):
    model = Review
    extra = 0
    fields = ['user', 'comment', 'parent']
    readonly_fields = ['user', 'created_date']


@admin.register(UserProfile)
class UserProfileAdmin(admin.ModelAdmin):
    list_display = ['username', 'email', 'first_name', 'last_name', 'is_official', 'close_account', 'date_registered']
    list_filter = ['is_official', 'close_account', 'date_registered']
    search_fields = ['username', 'email', 'first_name', 'last_name']
    readonly_fields = ['date_registered', 'last_login', 'date_joined']

    fieldsets = (
        ('Основная информация', {
            'fields': ('username', 'email', 'password')
        }),
        ('Персональные данные', {
            'fields': ('first_name', 'last_name', 'age', 'phone_number', 'bio', 'user_photo', 'user_link')
        }),
        ('Статус', {
            'fields': ('is_official', 'close_account', 'is_active', 'is_staff', 'is_superuser')
        }),
        ('Даты', {
            'fields': ('date_registered', 'last_login', 'date_joined')
        }),
    )


@admin.register(Following)
class FollowingAdmin(admin.ModelAdmin):
    list_display = ['follower', 'following', 'created_date']
    list_filter = ['created_date']
    search_fields = ['follower__username', 'following__username']
    readonly_fields = ['created_date']


@admin.register(HashTag)
class HashTagAdmin(admin.ModelAdmin):
    list_display = ['hashtag_name']
    search_fields = ['hashtag_name']


@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = ['author', 'description', 'created_date', 'get_count_post_like']
    list_filter = ['created_date']
    search_fields = ['author__username', 'description']
    readonly_fields = ['created_date', 'get_count_post_like', 'get_count_comments']
    filter_horizontal = ['hashtag', 'people']
    inlines = [PostContentInline, PostLikeInline, ReviewInline]

    fieldsets = (
        ('Основное', {
            'fields': ('author', 'description')
        }),
        ('Дополнительно', {
            'fields': ('hashtag', 'people')
        }),
        ('Статистика', {
            'fields': ('created_date', 'get_count_post_like', 'get_count_comments')
        }),
    )


@admin.register(PostContent)
class PostContentAdmin(admin.ModelAdmin):
    list_display = ['post', 'content', 'created_date']
    list_filter = ['created_date']
    search_fields = ['post__author__username']
    readonly_fields = ['created_date']


@admin.register(PostLike)
class PostLikeAdmin(admin.ModelAdmin):
    list_display = ['user', 'post', 'like', 'created_date']
    list_filter = ['like', 'created_date']
    search_fields = ['user__username', 'post__author__username']
    readonly_fields = ['created_date']


class ReviewLikeInline(admin.TabularInline):
    model = ReviewLike
    extra = 0
    readonly_fields = ['user', 'like', 'created_date']


@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):
    list_display = ['user', 'post', 'comment', 'parent', 'created_date', 'get_count_review_like']
    list_filter = ['created_date']
    search_fields = ['user__username', 'post__author__username', 'comment']
    readonly_fields = ['created_date', 'get_count_review_like']
    inlines = [ReviewLikeInline]


@admin.register(ReviewLike)
class ReviewLikeAdmin(admin.ModelAdmin):
    list_display = ['user', 'review', 'like', 'created_date']
    list_filter = ['like', 'created_date']
    search_fields = ['user__username']
    readonly_fields = ['created_date']


@admin.register(Nots)
class NotsAdmin(admin.ModelAdmin):
    list_display = ['user', 'description', 'created_date']
    list_filter = ['created_date']
    search_fields = ['user__username', 'description']
    readonly_fields = ['created_date']


@admin.register(Stories)
class StoriesAdmin(admin.ModelAdmin):
    list_display = ['user', 'is_active', 'created_date']
    list_filter = ['is_active', 'created_date']
    search_fields = ['user__username']
    readonly_fields = ['created_date']


class ArchiveItemsInline(admin.TabularInline):
    model = ArchiveItems
    extra = 1
    readonly_fields = ['created_date']


@admin.register(Archive)
class ArchiveAdmin(admin.ModelAdmin):
    list_display = ['user', 'created_date']
    list_filter = ['created_date']
    search_fields = ['user__username']
    readonly_fields = ['created_date']
    inlines = [ArchiveItemsInline]


@admin.register(ArchiveItems)
class ArchiveItemsAdmin(admin.ModelAdmin):
    list_display = ['archive', 'stories', 'created_date']
    list_filter = ['created_date']
    search_fields = ['archive__user__username']
    readonly_fields = ['created_date']

