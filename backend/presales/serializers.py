from rest_framework import serializers
from django.contrib.auth.models import User
from .models import (
    Customer, Project, Requirement, SolutionDocument,
    QuoteVersion, QuoteItem, BiddingTask, ReviewComment,
    DeliveryDeadline, WinLossRecord, ActivityLog
)


class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id', 'username', 'first_name', 'last_name', 'email']


class CustomerSerializer(serializers.ModelSerializer):
    created_by_name = serializers.CharField(source='created_by.username', read_only=True)
    project_count = serializers.IntegerField(source='projects.count', read_only=True)
    
    class Meta:
        model = Customer
        fields = '__all__'
        read_only_fields = ['created_at', 'updated_at']


class CustomerListSerializer(serializers.ModelSerializer):
    class Meta:
        model = Customer
        fields = ['id', 'name', 'industry', 'scale', 'contact_name', 'contact_phone']


class ProjectSerializer(serializers.ModelSerializer):
    customer_name = serializers.CharField(source='customer.name', read_only=True)
    sales_manager_name = serializers.CharField(source='sales_manager.username', read_only=True)
    presales_engineer_name = serializers.CharField(source='presales_engineer.username', read_only=True)
    requirement_count = serializers.IntegerField(source='requirements.count', read_only=True)
    document_count = serializers.IntegerField(source='documents.count', read_only=True)
    quote_count = serializers.IntegerField(source='quotes.count', read_only=True)
    bidding_count = serializers.IntegerField(source='bidding_tasks.count', read_only=True)
    
    class Meta:
        model = Project
        fields = '__all__'
        read_only_fields = ['created_at', 'updated_at']


class ProjectListSerializer(serializers.ModelSerializer):
    customer_name = serializers.CharField(source='customer.name', read_only=True)
    
    class Meta:
        model = Project
        fields = ['id', 'name', 'customer', 'customer_name', 'status', 'priority', 
                  'expected_amount', 'expected_close_date', 'sales_manager']


class RequirementSerializer(serializers.ModelSerializer):
    project_name = serializers.CharField(source='project.name', read_only=True)
    created_by_name = serializers.CharField(source='created_by.username', read_only=True)
    assigned_to_name = serializers.CharField(source='assigned_to.username', read_only=True)
    
    class Meta:
        model = Requirement
        fields = '__all__'
        read_only_fields = ['created_at', 'updated_at']


class RequirementListSerializer(serializers.ModelSerializer):
    project_name = serializers.CharField(source='project.name', read_only=True)
    
    class Meta:
        model = Requirement
        fields = ['id', 'title', 'project', 'project_name', 'requirement_type', 
                  'priority', 'status', 'created_at', 'assigned_to']


class SolutionDocumentSerializer(serializers.ModelSerializer):
    project_name = serializers.CharField(source='project.name', read_only=True)
    created_by_name = serializers.CharField(source='created_by.username', read_only=True)
    
    class Meta:
        model = SolutionDocument
        fields = '__all__'
        read_only_fields = ['created_at', 'updated_at']


class SolutionDocumentListSerializer(serializers.ModelSerializer):
    project_name = serializers.CharField(source='project.name', read_only=True)
    
    class Meta:
        model = SolutionDocument
        fields = ['id', 'title', 'project', 'project_name', 'doc_type', 
                  'version', 'status', 'created_at']


class QuoteItemSerializer(serializers.ModelSerializer):
    class Meta:
        model = QuoteItem
        fields = '__all__'


class QuoteVersionSerializer(serializers.ModelSerializer):
    project_name = serializers.CharField(source='project.name', read_only=True)
    created_by_name = serializers.CharField(source='created_by.username', read_only=True)
    approved_by_name = serializers.CharField(source='approved_by.username', read_only=True)
    items = QuoteItemSerializer(many=True, read_only=True)
    item_count = serializers.IntegerField(source='items.count', read_only=True)
    
    class Meta:
        model = QuoteVersion
        fields = '__all__'
        read_only_fields = ['created_at', 'updated_at', 'final_amount']


class QuoteVersionListSerializer(serializers.ModelSerializer):
    project_name = serializers.CharField(source='project.name', read_only=True)
    
    class Meta:
        model = QuoteVersion
        fields = ['id', 'version_name', 'project', 'project_name', 'version_number',
                  'total_amount', 'discount_amount', 'final_amount', 'status', 'created_at']


class BiddingTaskSerializer(serializers.ModelSerializer):
    project_name = serializers.CharField(source='project.name', read_only=True)
    responsible_person_name = serializers.CharField(source='responsible_person.username', read_only=True)
    team_members_names = serializers.SerializerMethodField()
    days_until_deadline = serializers.SerializerMethodField()
    
    class Meta:
        model = BiddingTask
        fields = '__all__'
        read_only_fields = ['created_at', 'updated_at']
    
    def get_team_members_names(self, obj):
        return [user.username for user in obj.team_members.all()]
    
    def get_days_until_deadline(self, obj):
        from django.utils import timezone
        from datetime import datetime
        if obj.deadline:
            delta = obj.deadline - timezone.now()
            return delta.days
        return None


class BiddingTaskListSerializer(serializers.ModelSerializer):
    project_name = serializers.CharField(source='project.name', read_only=True)
    days_until_deadline = serializers.SerializerMethodField()
    
    class Meta:
        model = BiddingTask
        fields = ['id', 'task_name', 'project', 'project_name', 'bidding_type', 
                  'deadline', 'status', 'days_until_deadline', 'bond_paid']
    
    def get_days_until_deadline(self, obj):
        from django.utils import timezone
        if obj.deadline:
            delta = obj.deadline - timezone.now()
            return delta.days
        return None


class ReviewCommentSerializer(serializers.ModelSerializer):
    reviewer_name = serializers.CharField(source='reviewer.username', read_only=True)
    content_object = serializers.SerializerMethodField()
    
    class Meta:
        model = ReviewComment
        fields = '__all__'
        read_only_fields = ['reviewed_at']
    
    def get_content_object(self, obj):
        try:
            return str(obj.content_object)
        except:
            return None


class ReviewCommentListSerializer(serializers.ModelSerializer):
    reviewer_name = serializers.CharField(source='reviewer.username', read_only=True)
    
    class Meta:
        model = ReviewComment
        fields = ['id', 'review_type', 'reviewer', 'reviewer_name', 'result', 'reviewed_at']


class DeliveryDeadlineSerializer(serializers.ModelSerializer):
    project_name = serializers.CharField(source='project.name', read_only=True)
    responsible_person_name = serializers.CharField(source='responsible_person.username', read_only=True)
    days_remaining = serializers.SerializerMethodField()
    
    class Meta:
        model = DeliveryDeadline
        fields = '__all__'
        read_only_fields = ['created_at', 'updated_at']
    
    def get_days_remaining(self, obj):
        from django.utils import timezone
        from datetime import date
        if obj.planned_date:
            delta = obj.planned_date - date.today()
            return delta.days
        return None


class DeliveryDeadlineListSerializer(serializers.ModelSerializer):
    project_name = serializers.CharField(source='project.name', read_only=True)
    days_remaining = serializers.SerializerMethodField()
    
    class Meta:
        model = DeliveryDeadline
        fields = ['id', 'title', 'project', 'project_name', 'milestone_type',
                  'planned_date', 'status', 'days_remaining']
    
    def get_days_remaining(self, obj):
        from django.utils import timezone
        from datetime import date
        if obj.planned_date:
            delta = obj.planned_date - date.today()
            return delta.days
        return None


class WinLossRecordSerializer(serializers.ModelSerializer):
    project_name = serializers.CharField(source='project.name', read_only=True)
    customer_name = serializers.CharField(source='project.customer.name', read_only=True)
    recorded_by_name = serializers.CharField(source='recorded_by.username', read_only=True)
    
    class Meta:
        model = WinLossRecord
        fields = '__all__'
        read_only_fields = ['recorded_at']


class WinLossRecordListSerializer(serializers.ModelSerializer):
    project_name = serializers.CharField(source='project.name', read_only=True)
    customer_name = serializers.CharField(source='project.customer.name', read_only=True)
    
    class Meta:
        model = WinLossRecord
        fields = ['id', 'project', 'project_name', 'customer_name', 'result', 
                  'final_amount', 'lost_reason', 'recorded_at']


class ActivityLogSerializer(serializers.ModelSerializer):
    user_name = serializers.CharField(source='user.username', read_only=True)
    
    class Meta:
        model = ActivityLog
        fields = '__all__'
        read_only_fields = ['created_at']


class DashboardStatsSerializer(serializers.Serializer):
    total_projects = serializers.IntegerField()
    active_projects = serializers.IntegerField()
    won_projects = serializers.IntegerField()
    lost_projects = serializers.IntegerField()
    total_customers = serializers.IntegerField()
    pending_requirements = serializers.IntegerField()
    active_biddings = serializers.IntegerField()
    upcoming_deadlines = serializers.IntegerField()
    total_pipeline_amount = serializers.DecimalField(max_digits=15, decimal_places=2)
    won_amount = serializers.DecimalField(max_digits=15, decimal_places=2)


class ProjectStatusStatsSerializer(serializers.Serializer):
    status = serializers.CharField()
    status_display = serializers.CharField()
    count = serializers.IntegerField()
    amount = serializers.DecimalField(max_digits=15, decimal_places=2)


class MonthlyTrendSerializer(serializers.Serializer):
    month = serializers.CharField()
    new_projects = serializers.IntegerField()
    won_projects = serializers.IntegerField()
    won_amount = serializers.DecimalField(max_digits=15, decimal_places=2)
