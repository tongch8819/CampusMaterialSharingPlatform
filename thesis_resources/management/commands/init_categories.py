from django.core.management.base import BaseCommand
from thesis_resources.models import Category

class Command(BaseCommand):
    help = '初始化分类标签数据'

    def handle(self, *args, **options):
        # 一级标签：学科（parent_id_id设为None，无父标签）
        cate1 = Category.objects.create(
            name="计算机科学与技术", 
            level=1, 
            parent_id_id=None,  # 修正：用parent_id_id赋值
            keywords="计算机,CS,编程,软件,硬件"
        )
        cate2 = Category.objects.create(
            name="数学", 
            level=1, 
            parent_id_id=None,  # 修正
            keywords="数学,高数,线性代数,概率论,微积分"
        )
        
        # 二级标签：课程（parent_id_id赋值为一级标签的ID）
        cate1_1 = Category.objects.create(
            name="计算机组成原理", 
            level=2, 
            parent_id_id=cate1.id,  # 修正
            keywords="计组,计算机组成,硬件原理,CPU,内存"
        )
        cate1_2 = Category.objects.create(
            name="操作系统", 
            level=2, 
            parent_id_id=cate1.id,  # 修正
            keywords="OS,操作系统,进程,内存管理,文件系统"
        )
        
        cate2_1 = Category.objects.create(
            name="高等数学", 
            level=2, 
            parent_id_id=cate2.id,  # 修正
            keywords="高数,微积分,极限,导数,积分"
        )
        
        # 三级标签：资料类型（parent_id_id赋值为二级标签的ID）
        Category.objects.create(
            name="课件", 
            level=3, 
            parent_id_id=cate1_1.id,  # 修正
            keywords="课件,PPT,讲义,幻灯片,教案"
        )
        Category.objects.create(
            name="习题", 
            level=3, 
            parent_id_id=cate1_1.id,  # 修正
            keywords="习题,作业,练习题,课后题,习题集"
        )
        Category.objects.create(
            name="期末试题", 
            level=3, 
            parent_id_id=cate1_1.id,  # 修正
            keywords="期末,试题,真题,考卷,考试"
        )
        
        self.stdout.write(self.style.SUCCESS("分类标签初始化成功！"))