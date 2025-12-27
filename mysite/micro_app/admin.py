from django.contrib import admin
from .models import *

admin.site.register(UserProfile)
admin.site.register(Following)
admin.site.register(HashTag)
admin.site.register(Post)
admin.site.register(PostContent)
admin.site.register(PostLike)
admin.site.register(Review)
admin.site.register(ReviewLike)
admin.site.register(Nots)
admin.site.register(Stories)
admin.site.register(Archive)
admin.site.register(ArchiveItems)
