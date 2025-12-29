from django.db import models
from django.utils import timezone


class User(models.Model):
    """用户表：存储用户信息与权限"""
    ROLE_CHOICES = (
        (0, '学生'),
        (1, '教师'),
        (2, '管理员'),
    )
    id = models.BigAutoField(primary_key=True)
    username = models.CharField(max_length=50, unique=True, verbose_name="用户名（学号/工号）")
    password = models.CharField(max_length=128, verbose_name="密码（加密存储）")
    real_name = models.CharField(max_length=50, verbose_name="真实姓名")
    email = models.EmailField(unique=True, null=True, blank=True, verbose_name="邮箱")
    phone = models.CharField(max_length=20, null=True, blank=True, verbose_name="手机号")
    role = models.SmallIntegerField(choices=ROLE_CHOICES, default=0, verbose_name="角色")
    department = models.CharField(max_length=100, verbose_name="院系")
    grade = models.CharField(max_length=20, null=True, blank=True, verbose_name="年级（仅学生）")
    is_active = models.BooleanField(default=True, verbose_name="是否激活")
    created_at = models.DateTimeField(default=timezone.now, verbose_name="创建时间")
    updated_at = models.DateTimeField(auto_now=True, verbose_name="更新时间")

    class Meta:
        db_table = 'user'
        verbose_name = "用户"
        verbose_name_plural = "用户"
        indexes = [
            models.Index(fields=['department']),
        ]

    def __str__(self):
        return f"{self.real_name}（{self.username}）"


class Category(models.Model):
    """分类标签表：三级标签体系（学科-课程-资料类型）"""
    LEVEL_CHOICES = (
        (1, '学科'),
        (2, '课程'),
        (3, '资料类型'),
    )
    id = models.BigAutoField(primary_key=True)
    name = models.CharField(max_length=100, verbose_name="标签名称")
    # parent_id = models.ForeignKey('self', on_delete=models.CASCADE, null=True, blank=True, 
    #                              related_name='children', verbose_name="父标签ID")
    parent_id = models.ForeignKey(
        'self', 
        on_delete=models.CASCADE, 
        null=True, 
        blank=True, 
        related_name='children', 
        verbose_name="父标签ID",
        db_column='parent_id'  # 新增：指定数据库字段名
    )
    level = models.SmallIntegerField(choices=LEVEL_CHOICES, verbose_name="层级")
    keywords = models.TextField(null=True, blank=True, verbose_name="核心关键词库（逗号分隔）")
    is_active = models.BooleanField(default=True, verbose_name="是否启用")
    created_at = models.DateTimeField(default=timezone.now, verbose_name="创建时间")

    class Meta:
        db_table = 'category'
        verbose_name = "分类标签"
        verbose_name_plural = "分类标签"
        indexes = [
            models.Index(fields=['parent_id']),
            models.Index(fields=['level']),
        ]

    def __str__(self):
        return self.name


class Resource(models.Model):
    """资料表：存储资料文件属性与分类信息"""
    id = models.BigAutoField(primary_key=True)
    title = models.CharField(max_length=200, verbose_name="资料标题")
    description = models.TextField(null=True, blank=True, verbose_name="资料描述")
    file_name = models.CharField(max_length=255, verbose_name="原始文件名")
    file_path = models.CharField(max_length=512, verbose_name="服务器存储路径")
    file_size = models.BigIntegerField(verbose_name="文件大小（字节）")
    file_type = models.CharField(max_length=50, verbose_name="文件类型（如pdf、docx）")
    hash_value = models.CharField(max_length=64, unique=True, verbose_name="文件哈希值（MD5）")
    category_id = models.ForeignKey(Category, on_delete=models.SET_NULL, null=True, blank=True,
                                   related_name='resources', verbose_name="分类标签ID")
    uploader_id = models.ForeignKey(User, on_delete=models.CASCADE, 
                                   related_name='uploaded_resources', verbose_name="上传者ID")
    download_count = models.IntegerField(default=0, verbose_name="下载次数")
    is_public = models.BooleanField(default=False, verbose_name="是否公开（0-私有，1-公开）")
    status = models.BooleanField(default=True, verbose_name="状态（1-正常，0-已删除）")
    created_at = models.DateTimeField(default=timezone.now, verbose_name="上传时间")
    updated_at = models.DateTimeField(auto_now=True, verbose_name="更新时间")

    class Meta:
        db_table = 'resource'
        verbose_name = "学习资料"
        verbose_name_plural = "学习资料"
        indexes = [
            models.Index(fields=['uploader_id']),
            models.Index(fields=['category_id']),
            models.Index(fields=['created_at']),
        ]

    def __str__(self):
        return self.title

    def get_file_size_display(self):
        """格式化文件大小为MB/KB"""
        if self.file_size >= 1024 * 1024:
            return f"{self.file_size / (1024 * 1024):.2f} MB"
        else:
            return f"{self.file_size / 1024:.2f} KB"


class Share(models.Model):
    """共享表：管理资料的指定共享关系"""
    SHARE_TYPE_CHOICES = (
        (1, '指定用户'),
        (2, '指定班级'),
    )
    id = models.BigAutoField(primary_key=True)
    resource_id = models.ForeignKey(Resource, on_delete=models.CASCADE,
                                   related_name='shares', verbose_name="被共享的资料ID")
    share_type = models.SmallIntegerField(choices=SHARE_TYPE_CHOICES, verbose_name="共享类型")
    target_id = models.CharField(max_length=100, verbose_name="目标ID（用户ID或班级名称）")
    share_desc = models.CharField(max_length=500, null=True, blank=True, verbose_name="共享说明")
    expire_time = models.DateTimeField(null=True, blank=True, verbose_name="过期时间（NULL为永久）")
    creator_id = models.ForeignKey(User, on_delete=models.CASCADE,
                                  related_name='created_shares', verbose_name="创建共享的用户ID")
    created_at = models.DateTimeField(default=timezone.now, verbose_name="创建时间")

    class Meta:
        db_table = 'share'
        verbose_name = "资料共享"
        verbose_name_plural = "资料共享"
        indexes = [
            models.Index(fields=['resource_id']),
            models.Index(fields=['target_id', 'share_type']),
        ]

    def __str__(self):
        return f"{self.get_share_type_display()}：{self.target_id} - {self.resource_id.title}"


class Favorite(models.Model):
    """收藏表：记录用户收藏的资料"""
    id = models.BigAutoField(primary_key=True)
    user_id = models.ForeignKey(User, on_delete=models.CASCADE,
                               related_name='favorites', verbose_name="用户ID")
    resource_id = models.ForeignKey(Resource, on_delete=models.CASCADE,
                                   related_name='favorited_by', verbose_name="资料ID")
    remark = models.CharField(max_length=500, null=True, blank=True, verbose_name="收藏备注")
    created_at = models.DateTimeField(default=timezone.now, verbose_name="收藏时间")

    class Meta:
        db_table = 'favorite'
        verbose_name = "资料收藏"
        verbose_name_plural = "资料收藏"
        unique_together = ('user_id', 'resource_id')  # 防止重复收藏
        indexes = [
            models.Index(fields=['user_id']),
        ]

    def __str__(self):
        return f"{self.user_id.real_name} 收藏了 {self.resource_id.title}"


class Comment(models.Model):
    """评论表：资料的用户评论互动"""
    id = models.BigAutoField(primary_key=True)
    resource_id = models.ForeignKey(Resource, on_delete=models.CASCADE,
                                   related_name='comments', verbose_name="资料ID")
    user_id = models.ForeignKey(User, on_delete=models.CASCADE,
                               related_name='comments', verbose_name="评论用户ID")
    content = models.TextField(verbose_name="评论内容")
    parent_id = models.ForeignKey('self', on_delete=models.CASCADE, null=True, blank=True,
                                 related_name='replies', verbose_name="父评论ID（回复用）")
    is_anonymous = models.BooleanField(default=False, verbose_name="是否匿名")
    created_at = models.DateTimeField(default=timezone.now, verbose_name="评论时间")

    class Meta:
        db_table = 'comment'
        verbose_name = "资料评论"
        verbose_name_plural = "资料评论"
        indexes = [
            models.Index(fields=['resource_id']),
            models.Index(fields=['parent_id']),
        ]

    def __str__(self):
        return f"{self.user_id.real_name} 评论：{self.content[:20]}..."