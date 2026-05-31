import random
from datetime import datetime, timedelta
from decimal import Decimal
from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from django.utils import timezone
from presales.models import (
    Customer, Project, Requirement, SolutionDocument,
    QuoteVersion, QuoteItem, BiddingTask, DeliveryDeadline, WinLossRecord
)


class Command(BaseCommand):
    help = 'Initialize seed data for the presales system'

    def handle(self, *args, **options):
        self.stdout.write('Creating seed data...')
        
        # Create users
        self.create_users()
        
        # Create customers
        self.create_customers()
        
        # Create projects
        self.create_projects()
        
        # Create requirements
        self.create_requirements()
        
        # Create documents
        self.create_documents()
        
        # Create quotes
        self.create_quotes()
        
        # Create bidding tasks
        self.create_biddings()
        
        # Create deadlines
        self.create_deadlines()
        
        # Create win/loss records
        self.create_win_loss_records()
        
        self.stdout.write(self.style.SUCCESS('Seed data created successfully!'))
    
    def create_users(self):
        if not User.objects.filter(username='admin').exists():
            User.objects.create_superuser('admin', 'admin@example.com', 'admin123')
            self.stdout.write('Created user: admin/admin123')
        
        if not User.objects.filter(username='sales').exists():
            User.objects.create_user('sales', 'sales@example.com', 'sales123')
            self.stdout.write('Created user: sales/sales123')
    
    def create_customers(self):
        customers_data = [
            {'name': '中国银行', 'industry': 'finance', 'scale': 'enterprise'},
            {'name': '华为技术有限公司', 'industry': 'technology', 'scale': 'enterprise'},
            {'name': '北京协和医院', 'industry': 'healthcare', 'scale': 'large'},
            {'name': '清华大学', 'industry': 'education', 'scale': 'large'},
            {'name': '京东集团', 'industry': 'retail', 'scale': 'enterprise'},
            {'name': '比亚迪汽车', 'industry': 'manufacturing', 'scale': 'enterprise'},
            {'name': '北京市政府', 'industry': 'government', 'scale': 'enterprise'},
            {'name': '字节跳动', 'industry': 'technology', 'scale': 'enterprise'},
        ]
        
        admin = User.objects.get(username='admin')
        for data in customers_data:
            if not Customer.objects.filter(name=data['name']).exists():
                Customer.objects.create(
                    name=data['name'],
                    industry=data['industry'],
                    scale=data['scale'],
                    contact_name=f'{data["name"]} 联系人',
                    contact_phone=f'138{random.randint(10000000, 99999999)}',
                    contact_email=f'contact@{data["name"].lower().replace(" ", "")}.com',
                    address='北京市朝阳区',
                    description=f'{data["name"]} 是一家领先的{data["industry"]}企业',
                    created_by=admin
                )
        self.stdout.write(f'Created {len(customers_data)} customers')
    
    def create_projects(self):
        customers = list(Customer.objects.all())
        users = list(User.objects.all())
        
        projects_data = [
            {'name': '核心银行系统升级', 'status': 'won', 'priority': 'high', 'expected_amount': 5000000},
            {'name': '数据中心建设', 'status': 'bidding', 'priority': 'urgent', 'expected_amount': 8000000},
            {'name': '智慧校园平台', 'status': 'proposing', 'priority': 'medium', 'expected_amount': 2000000},
            {'name': '医疗信息化系统', 'status': 'quoting', 'priority': 'high', 'expected_amount': 3500000},
            {'name': '供应链管理平台', 'status': 'negotiating', 'priority': 'high', 'expected_amount': 4500000},
            {'name': '智能制造MES系统', 'status': 'prospect', 'priority': 'medium', 'expected_amount': 6000000},
            {'name': '政务云平台', 'status': 'qualifying', 'priority': 'high', 'expected_amount': 10000000},
            {'name': '企业ERP系统', 'status': 'lost', 'priority': 'medium', 'expected_amount': 3000000},
        ]
        
        for i, data in enumerate(projects_data):
            if not Project.objects.filter(name=data['name']).exists():
                customer = customers[i % len(customers)]
                Project.objects.create(
                    name=data['name'],
                    customer=customer,
                    description=f'{data["name"]} 项目描述',
                    status=data['status'],
                    priority=data['priority'],
                    expected_amount=data['expected_amount'],
                    expected_close_date=timezone.now().date() + timedelta(days=random.randint(30, 180)),
                    sales_manager=random.choice(users),
                    presales_engineer=random.choice(users)
                )
        self.stdout.write(f'Created {len(projects_data)} projects')
    
    def create_requirements(self):
        projects = list(Project.objects.all())
        users = list(User.objects.all())
        
        requirement_types = ['functional', 'technical', 'business', 'integration', 'security']
        
        for project in projects:
            for i in range(random.randint(2, 5)):
                req_type = random.choice(requirement_types)
                Requirement.objects.create(
                    project=project,
                    title=f'{project.name} 需求 {i+1}',
                    requirement_type=req_type,
                    description=f'这是一个{req_type}类型的需求描述',
                    priority=random.randint(1, 5),
                    status=random.choice(['draft', 'pending', 'analyzing', 'reviewed', 'approved']),
                    created_by=random.choice(users),
                    assigned_to=random.choice(users) if random.random() > 0.3 else None
                )
        self.stdout.write('Created requirements')
    
    def create_documents(self):
        projects = list(Project.objects.all())
        users = list(User.objects.all())
        
        doc_types = ['proposal', 'architecture', 'technical', 'implementation', 'training']
        
        for project in projects:
            for i in range(random.randint(1, 3)):
                doc_type = random.choice(doc_types)
                SolutionDocument.objects.create(
                    project=project,
                    title=f'{project.name} {doc_type}方案',
                    doc_type=doc_type,
                    version=f'v{random.randint(1, 3)}.{random.randint(0, 9)}',
                    content=f'这是{doc_type}方案的详细内容...',
                    status=random.choice(['draft', 'reviewing', 'approved', 'final']),
                    created_by=random.choice(users)
                )
        self.stdout.write('Created documents')
    
    def create_quotes(self):
        projects = list(Project.objects.all())
        users = list(User.objects.all())
        
        for project in projects:
            for i in range(random.randint(1, 3)):
                total = random.randint(100000, 10000000)
                discount = random.randint(0, int(total * 0.2))
                quote = QuoteVersion.objects.create(
                    project=project,
                    version_name=f'报价版本 {i+1}',
                    version_number=i+1,
                    total_amount=total,
                    discount_amount=discount,
                    valid_until=timezone.now().date() + timedelta(days=random.randint(15, 90)),
                    status=random.choice(['draft', 'internal_review', 'approved', 'sent']),
                    remark='报价备注信息',
                    created_by=random.choice(users)
                )
                
                # Create quote items
                for j in range(random.randint(2, 5)):
                    qty = random.randint(1, 10)
                    price = random.randint(10000, 500000)
                    QuoteItem.objects.create(
                        quote=quote,
                        item_name=f'项目{j+1}',
                        description=f'项目{j+1}描述',
                        quantity=qty,
                        unit='个',
                        unit_price=price,
                        sort_order=j
                    )
        self.stdout.write('Created quotes')
    
    def create_biddings(self):
        projects = list(Project.objects.filter(status__in=['bidding', 'won', 'lost']))
        users = list(User.objects.all())
        
        bidding_types = ['open', 'invitation', 'negotiation', 'inquiry']
        
        for project in projects:
            if not BiddingTask.objects.filter(project=project).exists():
                BiddingTask.objects.create(
                    project=project,
                    task_name=f'{project.name} 投标任务',
                    bidding_type=random.choice(bidding_types),
                    bidding_number=f'BD{random.randint(10000, 99999)}',
                    purchaser=project.customer.name,
                    agency='某某招标代理公司',
                    publish_date=timezone.now().date() - timedelta(days=random.randint(7, 30)),
                    deadline=timezone.now() + timedelta(days=random.randint(7, 30)),
                    opening_date=timezone.now() + timedelta(days=random.randint(7, 30)),
                    bond_amount=random.randint(50000, 500000),
                    bond_paid=random.random() > 0.3,
                    status='won' if project.status == 'won' else ('lost' if project.status == 'lost' else 'ongoing'),
                    bid_amount=project.expected_amount,
                    responsible_person=random.choice(users),
                    remark='投标备注'
                )
        self.stdout.write('Created bidding tasks')
    
    def create_deadlines(self):
        projects = list(Project.objects.all())
        users = list(User.objects.all())
        
        milestone_types = ['requirement', 'solution', 'demo', 'quote', 'bid', 'contract', 'delivery']
        
        for project in projects:
            for i, mtype in enumerate(random.sample(milestone_types, random.randint(2, 4))):
                DeliveryDeadline.objects.create(
                    project=project,
                    milestone_type=mtype,
                    title=f'{project.name} {mtype}节点',
                    description=f'{mtype}节点描述',
                    planned_date=timezone.now().date() + timedelta(days=random.randint(7, 90)),
                    reminder_days=random.randint(1, 7),
                    status=random.choice(['pending', 'in_progress', 'completed']),
                    responsible_person=random.choice(users)
                )
        self.stdout.write('Created deadlines')
    
    def create_win_loss_records(self):
        won_projects = list(Project.objects.filter(status='won'))
        lost_projects = list(Project.objects.filter(status='lost'))
        users = list(User.objects.all())
        
        lost_reasons = ['price', 'technology', 'relationship', 'competitor', 'budget']
        
        for project in won_projects:
            if not hasattr(project, 'win_loss_record'):
                WinLossRecord.objects.create(
                    project=project,
                    result='won',
                    final_amount=project.expected_amount * Decimal(str(random.uniform(0.9, 1.1))),
                    competitor='某某竞争对手',
                    lessons_learned='成功经验总结...',
                    recorded_by=random.choice(users)
                )
        
        for project in lost_projects:
            if not hasattr(project, 'win_loss_record'):
                WinLossRecord.objects.create(
                    project=project,
                    result='lost',
                    final_amount=project.expected_amount * Decimal(str(random.uniform(0.8, 0.95))),
                    competitor='中标竞争对手',
                    competitor_price=project.expected_amount * Decimal(str(random.uniform(0.85, 0.95))),
                    lost_reason=random.choice(lost_reasons),
                    lost_reason_detail='输单详细原因分析...',
                    lessons_learned='失败教训总结...',
                    recorded_by=random.choice(users)
                )
        
        self.stdout.write('Created win/loss records')
