CREATE TABLE `user` (
  `id` bigint(20) NOT NULL AUTO_INCREMENT COMMENT '用户ID',
  `username` varchar(50) NOT NULL UNIQUE COMMENT '用户名（学号/工号）',
  `password` varchar(128) NOT NULL COMMENT '加密存储的密码（建议用Django默认的PBKDF2算法）',
  `real_name` varchar(50) NOT NULL COMMENT '真实姓名',
  `email` varchar(100) UNIQUE COMMENT '邮箱',
  `phone` varchar(20) COMMENT '手机号',
  `role` tinyint(1) NOT NULL DEFAULT 0 COMMENT '角色：0-学生，1-教师，2-管理员',
  `department` varchar(100) NOT NULL COMMENT '院系（如：计算机学院、数学学院）',
  `grade` varchar(20) COMMENT '年级（仅学生，如：2021级）',
  `is_active` tinyint(1) NOT NULL DEFAULT 1 COMMENT '是否激活：1-正常，0-禁用',
  `created_at` datetime NOT NULL DEFAULT CURRENT_TIMESTAMP COMMENT '创建时间',
  `updated_at` datetime NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP COMMENT '更新时间',
  PRIMARY KEY (`id`),
  KEY `idx_department` (`department`) COMMENT '按院系查询索引'
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='用户表';


CREATE TABLE `category` (
  `id` bigint(20) NOT NULL AUTO_INCREMENT COMMENT '标签ID',
  `name` varchar(100) NOT NULL COMMENT '标签名称（如：计算机科学与技术、课件）',
  `parent_id` bigint(20) DEFAULT 0 COMMENT '父标签ID：0-一级标签（学科），非0-子标签',
  `level` tinyint(1) NOT NULL COMMENT '层级：1-学科，2-课程，3-资料类型',
  `keywords` text COMMENT '核心关键词库（用逗号分隔，如："期末试题,考试,真题"）',
  `is_active` tinyint(1) NOT NULL DEFAULT 1 COMMENT '是否启用',
  `created_at` datetime NOT NULL DEFAULT CURRENT_TIMESTAMP,
  PRIMARY KEY (`id`),
  KEY `idx_parent` (`parent_id`) COMMENT '父子标签关联索引',
  KEY `idx_level` (`level`) COMMENT '按层级筛选索引'
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='分类标签表（三级体系）';


CREATE TABLE `resource` (
  `id` bigint(20) NOT NULL AUTO_INCREMENT COMMENT '资料ID',
  `title` varchar(200) NOT NULL COMMENT '资料标题',
  `description` text COMMENT '资料描述（用户可手动填写）',
  `file_name` varchar(255) NOT NULL COMMENT '原始文件名（如：操作系统期末复习.pdf）',
  `file_path` varchar(512) NOT NULL COMMENT '服务器存储路径（如：/data/resources/2023/10/xxx.pdf）',
  `file_size` bigint(20) NOT NULL COMMENT '文件大小（字节）',
  `file_type` varchar(50) NOT NULL COMMENT '文件类型（如：pdf, docx, pptx）',
  `hash_value` varchar(64) NOT NULL UNIQUE COMMENT '文件哈希值（MD5，用于重复检测）',
  `category_id` bigint(20) COMMENT '分类标签ID（关联category表，NULL表示待分类）',
  `uploader_id` bigint(20) NOT NULL COMMENT '上传者ID（关联user表）',
  `download_count` int(11) NOT NULL DEFAULT 0 COMMENT '下载次数',
  `is_public` tinyint(1) NOT NULL DEFAULT 0 COMMENT '是否公开：0-私有，1-公开',
  `status` tinyint(1) NOT NULL DEFAULT 1 COMMENT '状态：1-正常，0-已删除',
  `created_at` datetime NOT NULL DEFAULT CURRENT_TIMESTAMP COMMENT '上传时间',
  `updated_at` datetime NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
  PRIMARY KEY (`id`),
  KEY `idx_uploader` (`uploader_id`) COMMENT '按上传者查询',
  KEY `idx_category` (`category_id`) COMMENT '按分类筛选',
  KEY `idx_created_at` (`created_at`) COMMENT '按时间排序',
  CONSTRAINT `fk_resource_uploader` FOREIGN KEY (`uploader_id`) REFERENCES `user` (`id`) ON DELETE CASCADE,
  CONSTRAINT `fk_resource_category` FOREIGN KEY (`category_id`) REFERENCES `category` (`id`) ON DELETE SET NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='资料表';

CREATE TABLE `share` (
  `id` bigint(20) NOT NULL AUTO_INCREMENT COMMENT '共享记录ID',
  `resource_id` bigint(20) NOT NULL COMMENT '被共享的资料ID（关联resource表）',
  `share_type` tinyint(1) NOT NULL COMMENT '共享类型：1-指定用户，2-指定班级',
  `target_id` varchar(100) NOT NULL COMMENT '目标ID：用户ID（share_type=1）或班级名称（如：计科2101）',
  `share_desc` varchar(500) COMMENT '共享说明',
  `expire_time` datetime COMMENT '过期时间（NULL表示永久）',
  `creator_id` bigint(20) NOT NULL COMMENT '创建共享的用户ID（关联user表）',
  `created_at` datetime NOT NULL DEFAULT CURRENT_TIMESTAMP,
  PRIMARY KEY (`id`),
  KEY `idx_resource` (`resource_id`) COMMENT '按资料查询共享记录',
  KEY `idx_target` (`target_id`, `share_type`) COMMENT '按目标用户/班级查询',
  CONSTRAINT `fk_share_resource` FOREIGN KEY (`resource_id`) REFERENCES `resource` (`id`) ON DELETE CASCADE,
  CONSTRAINT `fk_share_creator` FOREIGN KEY (`creator_id`) REFERENCES `user` (`id`) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='共享表';

CREATE TABLE `favorite` (
  `id` bigint(20) NOT NULL AUTO_INCREMENT COMMENT '收藏ID',
  `user_id` bigint(20) NOT NULL COMMENT '用户ID（关联user表）',
  `resource_id` bigint(20) NOT NULL COMMENT '资料ID（关联resource表）',
  `remark` varchar(500) COMMENT '收藏备注',
  `created_at` datetime NOT NULL DEFAULT CURRENT_TIMESTAMP COMMENT '收藏时间',
  PRIMARY KEY (`id`),
  UNIQUE KEY `uk_user_resource` (`user_id`, `resource_id`) COMMENT '防止重复收藏',
  KEY `idx_user` (`user_id`) COMMENT '查询用户的收藏',
  CONSTRAINT `fk_favorite_user` FOREIGN KEY (`user_id`) REFERENCES `user` (`id`) ON DELETE CASCADE,
  CONSTRAINT `fk_favorite_resource` FOREIGN KEY (`resource_id`) REFERENCES `resource` (`id`) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='收藏表';

CREATE TABLE `comment` (
  `id` bigint(20) NOT NULL AUTO_INCREMENT COMMENT '评论ID',
  `resource_id` bigint(20) NOT NULL COMMENT '资料ID（关联resource表）',
  `user_id` bigint(20) NOT NULL COMMENT '评论用户ID（关联user表）',
  `content` text NOT NULL COMMENT '评论内容',
  `parent_id` bigint(20) DEFAULT 0 COMMENT '父评论ID（0表示一级评论，用于回复功能）',
  `is_anonymous` tinyint(1) NOT NULL DEFAULT 0 COMMENT '是否匿名：1-匿名，0-实名',
  `created_at` datetime NOT NULL DEFAULT CURRENT_TIMESTAMP,
  PRIMARY KEY (`id`),
  KEY `idx_resource` (`resource_id`) COMMENT '按资料查询评论',
  KEY `idx_parent` (`parent_id`) COMMENT '按父评论查询回复',
  CONSTRAINT `fk_comment_resource` FOREIGN KEY (`resource_id`) REFERENCES `resource` (`id`) ON DELETE CASCADE,
  CONSTRAINT `fk_comment_user` FOREIGN KEY (`user_id`) REFERENCES `user` (`id`) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='评论表';