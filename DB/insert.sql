-- 插入一级学科标签
INSERT INTO `category` (`name`, `parent_id`, `level`, `keywords`) 
VALUES ('计算机科学与技术', 0, 1, '计算机,CS,编程'),
       ('数学', 0, 1, '数学,高数,线性代数');

-- 插入二级课程标签（关联计算机学科）
INSERT INTO `category` (`name`, `parent_id`, `level`, `keywords`)
VALUES ('计算机组成原理', 1, 2, '计组,计算机组成'),
       ('操作系统', 1, 2, 'OS,操作系统');