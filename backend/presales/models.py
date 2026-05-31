from django.db import models
from django.contrib.auth.models import User
from django.core.validators import MinValueValidator, MaxValueValidator


class Customer(models.Model):
    """客户信息"""
    INDUSTRY_CHOICES = [
        ('finance', '金融'),
        ('manufacturing', '制造业'),
        ('retail', '零售'),
        ('healthcare', '医疗健康'),
        ('education', '教育'),
        ('government', '政府'),
        ('technology', '科技'),
        ('other', '其他'),
    ]
    
    SCALE_CHOICES = [
        ('small', '小型'),
        ('medium', '中型'),
        ('large', '大型'),
        ('enterprise', '企业级'),
    ]
    
    name = models.CharField('客户名称', max_length=200)
    industry = models.CharField('所属行业', max_length=50, choices=INDUSTRY_CHOICES, default='other')
    scale = models.CharField('企业规模', max_length=50, choices=SCALE_CHOICES, default='medium')
    contact_name = models.CharField('联系人', max_length=100, blank=True)
    contact_phone = models.CharField('联系电话', max_length=50, blank=True)
    contact_email = models.EmailField('联系邮箱', blank=True)
    address = models.TextField('地址', blank=True)
    description = models.TextField('客户描述', blank=True)
    created_at = models.DateTimeField('创建时间', auto_now_add=True)
    updated_at = models.DateTimeField('更新时间', auto_now=True)
    created_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, related_name='customers')
    
    class Meta:
        verbose_name = '客户'
        verbose_name_plural = '客户管理'
        ordering = ['-created_at']
    
    def __str__(self):
        return self.name


class Project(models.Model):
    """客户项目"""
    STATUS_CHOICES = [
        ('prospect', '潜在'),
        ('qualifying', '资格确认'),
        ('proposing', '方案阶段'),
        ('quoting', '报价阶段'),
        ('bidding', '投标阶段'),
        ('negotiating', '商务谈判'),
        ('won', '已赢单'),
        ('lost', '已输单'),
        ('suspended', '暂停'),
    ]
    
    PRIORITY_CHOICES = [
        ('low', '低'),
        ('medium', '中'),
        ('high', '高'),
        ('urgent', '紧急'),
    ]
    
    name = models.CharField('项目名称', max_length=200)
    customer = models.ForeignKey(Customer, on_delete=models.CASCADE, related_name='projects', verbose_name='客户')
    description = models.TextField('项目描述', blank=True)
    status = models.CharField('项目状态', max_length=50, choices=STATUS_CHOICES, default='prospect')
    priority = models.CharField('优先级', max_length=50, choices=PRIORITY_CHOICES, default='medium')
    expected_amount = models.DecimalField('预计金额', max_digits=15, decimal_places=2, default=0)
    expected_close_date = models.DateField('预计成交日期', null=True, blank=True)
    actual_close_date = models.DateField('实际成交日期', null=True, blank=True)
    sales_manager = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, related_name='managed_projects', verbose_name='销售负责人')
    presales_engineer = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True, related_name='presales_projects', verbose_name='售前工程师')
    created_at = models.DateTimeField('创建时间', auto_now_add=True)
    updated_at = models.DateTimeField('更新时间', auto_now=True)
    
    class Meta:
        verbose_name = '项目'
        verbose_name_plural = '项目管理'
        ordering = ['-created_at']
    
    def __str__(self):
        return f"{self.name} ({self.customer.name})"


class Requirement(models.Model):
    """售前需求"""
    TYPE_CHOICES = [
        ('functional', '功能需求'),
        ('technical', '技术需求'),
        ('business', '业务需求'),
        ('integration', '集成需求'),
        ('security', '安全需求'),
        ('other', '其他'),
    ]
    
    STATUS_CHOICES = [
        ('draft', '草稿'),
        ('pending', '待分析'),
        ('analyzing', '分析中'),
        ('reviewed', '已评审'),
        ('approved', '已确认'),
        ('rejected', '已拒绝'),
    ]
    
    project = models.ForeignKey(Project, on_delete=models.CASCADE, related_name='requirements', verbose_name='项目')
    title = models.CharField('需求标题', max_length=200)
    requirement_type = models.CharField('需求类型', max_length=50, choices=TYPE_CHOICES, default='functional')
    description = models.TextField('需求描述')
    priority = models.IntegerField('优先级', default=3, validators=[MinValueValidator(1), MaxValueValidator(5)])
    status = models.CharField('状态', max_length=50, choices=STATUS_CHOICES, default='draft')
    attachment = models.FileField('附件', upload_to='requirements/%Y/%m/', blank=True, null=True)
    created_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, related_name='created_requirements')
    assigned_to = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True, related_name='assigned_requirements')
    created_at = models.DateTimeField('创建时间', auto_now_add=True)
    updated_at = models.DateTimeField('更新时间', auto_now=True)
    
    class Meta:
        verbose_name = '售前需求'
        verbose_name_plural = '需求管理'
        ordering = ['-created_at']
    
    def __str__(self):
        return self.title


class SolutionDocument(models.Model):
    """方案文档"""
    DOC_TYPE_CHOICES = [
        ('proposal', '解决方案'),
        ('architecture', '架构设计'),
        ('technical', '技术方案'),
        ('implementation', '实施方案'),
        ('training', '培训方案'),
        ('other', '其他'),
    ]
    
    STATUS_CHOICES = [
        ('draft', '草稿'),
        ('reviewing', '评审中'),
        ('approved', '已通过'),
        ('rejected', '已驳回'),
        ('final', '终版'),
    ]
    
    project = models.ForeignKey(Project, on_delete=models.CASCADE, related_name='documents', verbose_name='项目')
    title = models.CharField('文档标题', max_length=200)
    doc_type = models.CharField('文档类型', max_length=50, choices=DOC_TYPE_CHOICES, default='proposal')
    version = models.CharField('版本号', max_length=20, default='v1.0')
    content = models.TextField('文档内容', blank=True)
    file = models.FileField('文档文件', upload_to='documents/%Y/%m/', blank=True, null=True)
    status = models.CharField('状态', max_length=50, choices=STATUS_CHOICES, default='draft')
    created_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, related_name='created_documents')
    created_at = models.DateTimeField('创建时间', auto_now_add=True)
    updated_at = models.DateTimeField('更新时间', auto_now=True)
    
    class Meta:
        verbose_name = '方案文档'
        verbose_name_plural = '文档管理'
        ordering = ['-created_at']
    
    def __str__(self):
        return f"{self.title} ({self.version})"


class QuoteVersion(models.Model):
    """报价版本"""
    STATUS_CHOICES = [
        ('draft', '草稿'),
        ('internal_review', '内部评审'),
        ('pending_approval', '待审批'),
        ('approved', '已批准'),
        ('sent', '已发送'),
        ('accepted', '客户接受'),
        ('rejected', '客户拒绝'),
        ('expired', '已过期'),
    ]
    
    project = models.ForeignKey(Project, on_delete=models.CASCADE, related_name='quotes', verbose_name='项目')
    version_name = models.CharField('版本名称', max_length=100)
    version_number = models.IntegerField('版本号', default=1)
    total_amount = models.DecimalField('总金额', max_digits=15, decimal_places=2, default=0)
    discount_amount = models.DecimalField('折扣金额', max_digits=15, decimal_places=2, default=0)
    final_amount = models.DecimalField('最终金额', max_digits=15, decimal_places=2, default=0)
    valid_until = models.DateField('有效期至', null=True, blank=True)
    status = models.CharField('状态', max_length=50, choices=STATUS_CHOICES, default='draft')
    remark = models.TextField('备注', blank=True)
    file = models.FileField('报价文件', upload_to='quotes/%Y/%m/', blank=True, null=True)
    created_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, related_name='created_quotes')
    approved_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True, related_name='approved_quotes')
    approved_at = models.DateTimeField('审批时间', null=True, blank=True)
    created_at = models.DateTimeField('创建时间', auto_now_add=True)
    updated_at = models.DateTimeField('更新时间', auto_now=True)
    
    class Meta:
        verbose_name = '报价版本'
        verbose_name_plural = '报价管理'
        ordering = ['-created_at']
    
    def __str__(self):
        return f"{self.project.name} - {self.version_name}"
    
    def save(self, *args, **kwargs):
        self.final_amount = self.total_amount - self.discount_amount
        super().save(*args, **kwargs)


class QuoteItem(models.Model):
    """报价明细项"""
    quote = models.ForeignKey(QuoteVersion, on_delete=models.CASCADE, related_name='items', verbose_name='报价版本')
    item_name = models.CharField('项目名称', max_length=200)
    description = models.TextField('描述', blank=True)
    quantity = models.DecimalField('数量', max_digits=10, decimal_places=2, default=1)
    unit = models.CharField('单位', max_length=50, default='个')
    unit_price = models.DecimalField('单价', max_digits=15, decimal_places=2, default=0)
    total_price = models.DecimalField('总价', max_digits=15, decimal_places=2, default=0)
    sort_order = models.IntegerField('排序', default=0)
    
    class Meta:
        verbose_name = '报价明细'
        verbose_name_plural = '报价明细'
        ordering = ['sort_order', 'id']
    
    def save(self, *args, **kwargs):
        self.total_price = self.quantity * self.unit_price
        super().save(*args, **kwargs)
    
    def __str__(self):
        return self.item_name


class BiddingTask(models.Model):
    """投标任务"""
    STATUS_CHOICES = [
        ('preparing', '准备中'),
        ('ongoing', '进行中'),
        ('submitted', '已提交'),
        ('evaluating', '评标中'),
        ('won', '中标'),
        ('lost', '未中标'),
        ('cancelled', '已取消'),
    ]
    
    BIDDING_TYPE_CHOICES = [
        ('open', '公开招标'),
        ('invitation', '邀请招标'),
        ('negotiation', '竞争性谈判'),
        ('inquiry', '询价采购'),
        ('single', '单一来源'),
        ('other', '其他'),
    ]
    
    project = models.ForeignKey(Project, on_delete=models.CASCADE, related_name='bidding_tasks', verbose_name='项目')
    task_name = models.CharField('任务名称', max_length=200)
    bidding_type = models.CharField('招标类型', max_length=50, choices=BIDDING_TYPE_CHOICES, default='open')
    bidding_number = models.CharField('招标编号', max_length=100, blank=True)
    purchaser = models.CharField('采购单位', max_length=200, blank=True)
    agency = models.CharField('代理机构', max_length=200, blank=True)
    publish_date = models.DateField('发布日期', null=True, blank=True)
    deadline = models.DateTimeField('投标截止时间')
    opening_date = models.DateTimeField('开标时间', null=True, blank=True)
    bond_amount = models.DecimalField('保证金金额', max_digits=15, decimal_places=2, default=0)
    bond_paid = models.BooleanField('保证金已缴纳', default=False)
    status = models.CharField('状态', max_length=50, choices=STATUS_CHOICES, default='preparing')
    bid_amount = models.DecimalField('投标金额', max_digits=15, decimal_places=2, null=True, blank=True)
    bid_file = models.FileField('投标文件', upload_to='bids/%Y/%m/', blank=True, null=True)
    responsible_person = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, related_name='bidding_tasks')
    team_members = models.ManyToManyField(User, blank=True, related_name='bidding_team_tasks')
    remark = models.TextField('备注', blank=True)
    created_at = models.DateTimeField('创建时间', auto_now_add=True)
    updated_at = models.DateTimeField('更新时间', auto_now=True)
    
    class Meta:
        verbose_name = '投标任务'
        verbose_name_plural = '投标管理'
        ordering = ['deadline']
    
    def __str__(self):
        return self.task_name


class ReviewComment(models.Model):
    """评审意见"""
    REVIEW_TYPE_CHOICES = [
        ('requirement', '需求评审'),
        ('solution', '方案评审'),
        ('quote', '报价评审'),
        ('bid', '投标评审'),
        ('contract', '合同评审'),
    ]
    
    RESULT_CHOICES = [
        ('pending', '待评审'),
        ('pass', '通过'),
        ('pass_with_comments', '有条件通过'),
        ('reject', '驳回'),
        ('resubmit', '需重新提交'),
    ]
    
    review_type = models.CharField('评审类型', max_length=50, choices=REVIEW_TYPE_CHOICES)
    content_type = models.ForeignKey('contenttypes.ContentType', on_delete=models.CASCADE)
    object_id = models.PositiveIntegerField()
    
    reviewer = models.ForeignKey(User, on_delete=models.CASCADE, related_name='review_comments')
    result = models.CharField('评审结果', max_length=50, choices=RESULT_CHOICES, default='pending')
    comment = models.TextField('评审意见')
    suggestions = models.TextField('改进建议', blank=True)
    reviewed_at = models.DateTimeField('评审时间', auto_now_add=True)
    
    class Meta:
        verbose_name = '评审意见'
        verbose_name_plural = '评审管理'
        ordering = ['-reviewed_at']
    
    def __str__(self):
        return f"{self.reviewer.username} - {self.get_review_type_display()}"


class DeliveryDeadline(models.Model):
    """交付截止日期"""
    MILESTONE_TYPE_CHOICES = [
        ('requirement', '需求确认'),
        ('solution', '方案提交'),
        ('demo', '演示准备'),
        ('quote', '报价提交'),
        ('bid', '投标截止'),
        ('contract', '合同签署'),
        ('delivery', '项目交付'),
        ('acceptance', '验收完成'),
        ('payment', '回款完成'),
        ('other', '其他'),
    ]
    
    STATUS_CHOICES = [
        ('pending', '待开始'),
        ('in_progress', '进行中'),
        ('completed', '已完成'),
        ('delayed', '已延期'),
        ('cancelled', '已取消'),
    ]
    
    project = models.ForeignKey(Project, on_delete=models.CASCADE, related_name='deadlines', verbose_name='项目')
    milestone_type = models.CharField('里程碑类型', max_length=50, choices=MILESTONE_TYPE_CHOICES)
    title = models.CharField('标题', max_length=200)
    description = models.TextField('描述', blank=True)
    planned_date = models.DateField('计划日期')
    actual_date = models.DateField('实际日期', null=True, blank=True)
    reminder_days = models.IntegerField('提前提醒天数', default=3)
    status = models.CharField('状态', max_length=50, choices=STATUS_CHOICES, default='pending')
    responsible_person = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True, related_name='responsible_deadlines')
    is_notified = models.BooleanField('已通知', default=False)
    created_at = models.DateTimeField('创建时间', auto_now_add=True)
    updated_at = models.DateTimeField('更新时间', auto_now=True)
    
    class Meta:
        verbose_name = '交付截止'
        verbose_name_plural = '交付管理'
        ordering = ['planned_date']
    
    def __str__(self):
        return f"{self.project.name} - {self.title}"


class WinLossRecord(models.Model):
    """赢单/输单统计"""
    RESULT_CHOICES = [
        ('won', '赢单'),
        ('lost', '输单'),
        ('cancelled', '取消'),
    ]
    
    LOST_REASON_CHOICES = [
        ('price', '价格因素'),
        ('technology', '技术方案'),
        ('relationship', '客户关系'),
        ('competitor', '竞争对手'),
        ('budget', '预算问题'),
        ('schedule', '时间进度'),
        ('requirement', '需求变更'),
        ('other', '其他'),
    ]
    
    project = models.OneToOneField(Project, on_delete=models.CASCADE, related_name='win_loss_record', verbose_name='项目')
    result = models.CharField('结果', max_length=50, choices=RESULT_CHOICES)
    final_amount = models.DecimalField('最终金额', max_digits=15, decimal_places=2, null=True, blank=True)
    competitor = models.CharField('竞争对手', max_length=200, blank=True)
    competitor_price = models.DecimalField('竞争对手报价', max_digits=15, decimal_places=2, null=True, blank=True)
    lost_reason = models.CharField('输单原因', max_length=50, choices=LOST_REASON_CHOICES, blank=True)
    lost_reason_detail = models.TextField('输单详细原因', blank=True)
    lessons_learned = models.TextField('经验教训', blank=True)
    recorded_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, related_name='recorded_win_loss')
    recorded_at = models.DateTimeField('记录时间', auto_now_add=True)
    
    class Meta:
        verbose_name = '赢输单记录'
        verbose_name_plural = '赢输单统计'
        ordering = ['-recorded_at']
    
    def __str__(self):
        return f"{self.project.name} - {self.get_result_display()}"


class ActivityLog(models.Model):
    """活动日志"""
    ACTION_CHOICES = [
        ('create', '创建'),
        ('update', '更新'),
        ('delete', '删除'),
        ('review', '评审'),
        ('approve', '审批'),
        ('submit', '提交'),
        ('status_change', '状态变更'),
        ('comment', '评论'),
        ('file_upload', '文件上传'),
        ('other', '其他'),
    ]
    
    user = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, related_name='activity_logs')
    action = models.CharField('操作类型', max_length=50, choices=ACTION_CHOICES)
    content_type = models.CharField('对象类型', max_length=100)
    object_id = models.PositiveIntegerField('对象ID')
    object_repr = models.CharField('对象描述', max_length=200)
    description = models.TextField('操作描述')
    created_at = models.DateTimeField('操作时间', auto_now_add=True)
    
    class Meta:
        verbose_name = '活动日志'
        verbose_name_plural = '活动日志'
        ordering = ['-created_at']
    
    def __str__(self):
        return f"{self.user} - {self.get_action_display()} - {self.object_repr}"
