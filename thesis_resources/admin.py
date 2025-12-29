from django.contrib import admin
from .models import User, Category, Resource, Share, Favorite, Comment

@admin.register(User)
class UserAdmin(admin.ModelAdmin):
    list_display = ('id', 'username', 'real_name', 'department', 'role', 'is_active', 'created_at')
    search_fields = ('username', 'real_name', 'department')
    list_filter = ('role', 'department', 'is_active')
    date_hierarchy = 'created_at'

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'parent_id', 'level', 'keywords', 'is_active')
    search_fields = ('name', 'keywords')
    list_filter = ('level', 'is_active')
    raw_id_fields = ('parent_id',)  # 父标签选择优化

@admin.register(Resource)
class ResourceAdmin(admin.ModelAdmin):
    list_display = ('id', 'title', 'file_name', 'file_type', 'get_file_size_display', 
                   'uploader_id', 'category_id', 'is_public', 'created_at')
    search_fields = ('title', 'description', 'file_name')
    list_filter = ('file_type', 'category_id', 'is_public', 'status')
    raw_id_fields = ('uploader_id', 'category_id')
    date_hierarchy = 'created_at'

@admin.register(Share)
class ShareAdmin(admin.ModelAdmin):
    list_display = ('id', 'resource_id', 'get_share_type_display', 'target_id', 
                   'creator_id', 'expire_time', 'created_at')
    search_fields = ('target_id', 'share_desc')
    list_filter = ('share_type',)
    raw_id_fields = ('resource_id', 'creator_id')

@admin.register(Favorite)
class FavoriteAdmin(admin.ModelAdmin):
    list_display = ('id', 'user_id', 'resource_id', 'remark', 'created_at')
    search_fields = ('remark',)
    raw_id_fields = ('user_id', 'resource_id')
    date_hierarchy = 'created_at'

@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin):
    list_display = ('id', 'resource_id', 'user_id', 'content', 'is_anonymous', 
                   'parent_id', 'created_at')
    search_fields = ('content',)
    list_filter = ('is_anonymous',)
    raw_id_fields = ('resource_id', 'user_id', 'parent_id')
    date_hierarchy = 'created_at'