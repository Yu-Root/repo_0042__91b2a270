from django.shortcuts import get_object_or_404
from django.db.models import Q, Sum, Count, Case, When, Value, DecimalField
from django.utils import timezone
from django.contrib.contenttypes.models import ContentType
from django.contrib.auth.models import User
from rest_framework import viewsets, status, filters
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from django_filters.rest_framework import DjangoFilterBackend
from datetime import datetime, timedelta
from dateutil.relativedelta import relativedelta

from .models import (
    Customer, Project, Requirement, SolutionDocument,
    QuoteVersion, QuoteItem, BiddingTask, ReviewComment,
    DeliveryDeadline, WinLossRecord, ActivityLog
)
from .serializers import (
    CustomerSerializer, CustomerListSerializer,
    ProjectSerializer, ProjectListSerializer,
    RequirementSerializer, RequirementListSerializer,
    SolutionDocumentSerializer, SolutionDocumentListSerializer,
    QuoteVersionSerializer, QuoteVersionListSerializer, QuoteItemSerializer,
    BiddingTaskSerializer, BiddingTaskListSerializer,
    ReviewCommentSerializer, ReviewCommentListSerializer,
    DeliveryDeadlineSerializer, DeliveryDeadlineListSerializer,
    WinLossRecordSerializer, WinLossRecordListSerializer,
    ActivityLogSerializer, DashboardStatsSerializer,
    ProjectStatusStatsSerializer, MonthlyTrendSerializer,
    UserSerializer
)


class UserViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = User.objects.all()
    serializer_class = UserSerializer
    permission_classes = [IsAuthenticated]


class CustomerViewSet(viewsets.ModelViewSet):
    queryset = Customer.objects.all()
    serializer_class = CustomerSerializer
    permission_classes = [IsAuthenticated]
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['industry', 'scale']
    search_fields = ['name', 'contact_name', 'contact_phone', 'contact_email']
    ordering_fields = ['created_at', 'name', 'updated_at']
    
    def get_serializer_class(self):
        if self.action == 'list':
            return CustomerListSerializer
        return CustomerSerializer
    
    def perform_create(self, serializer):
        serializer.save(created_by=self.request.user)


class ProjectViewSet(viewsets.ModelViewSet):
    queryset = Project.objects.all()
    serializer_class = ProjectSerializer
    permission_classes = [IsAuthenticated]
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['status', 'priority', 'customer']
    search_fields = ['name', 'description']
    ordering_fields = ['created_at', 'expected_close_date', 'expected_amount', 'updated_at']
    
    def get_serializer_class(self):
        if self.action == 'list':
            return ProjectListSerializer
        return ProjectSerializer
    
    def get_queryset(self):
        queryset = Project.objects.all()
        status_filter = self.request.query_params.get('status_filter')
        if status_filter == 'active':
            queryset = queryset.exclude(status__in=['won', 'lost', 'suspended'])
        elif status_filter == 'closed':
            queryset = queryset.filter(status__in=['won', 'lost'])
        return queryset.select_related('customer', 'sales_manager', 'presales_engineer')
    
    @action(detail=True, methods=['post'])
    def change_status(self, request, pk=None):
        project = self.get_object()
        new_status = request.data.get('status')
        if new_status not in [s[0] for s in Project.STATUS_CHOICES]:
            return Response({'error': 'Invalid status'}, status=status.HTTP_400_BAD_REQUEST)
        
        old_status = project.status
        project.status = new_status
        if new_status in ['won', 'lost']:
            project.actual_close_date = timezone.now().date()
        project.save()
        
        ActivityLog.objects.create(
            user=request.user,
            action='status_change',
            content_type='Project',
            object_id=project.id,
            object_repr=str(project),
            description=f'项目状态从 {old_status} 变更为 {new_status}'
        )
        
        return Response({'status': 'success', 'new_status': new_status})


class RequirementViewSet(viewsets.ModelViewSet):
    queryset = Requirement.objects.all()
    serializer_class = RequirementSerializer
    permission_classes = [IsAuthenticated]
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['status', 'requirement_type', 'project', 'assigned_to']
    search_fields = ['title', 'description']
    ordering_fields = ['priority', 'created_at', 'updated_at']
    
    def get_serializer_class(self):
        if self.action == 'list':
            return RequirementListSerializer
        return RequirementSerializer
    
    def perform_create(self, serializer):
        serializer.save(created_by=self.request.user)


class SolutionDocumentViewSet(viewsets.ModelViewSet):
    queryset = SolutionDocument.objects.all()
    serializer_class = SolutionDocumentSerializer
    permission_classes = [IsAuthenticated]
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['status', 'doc_type', 'project']
    search_fields = ['title', 'content']
    ordering_fields = ['created_at', 'version', 'updated_at']
    
    def get_serializer_class(self):
        if self.action == 'list':
            return SolutionDocumentListSerializer
        return SolutionDocumentSerializer
    
    def perform_create(self, serializer):
        serializer.save(created_by=self.request.user)


class QuoteVersionViewSet(viewsets.ModelViewSet):
    queryset = QuoteVersion.objects.all()
    serializer_class = QuoteVersionSerializer
    permission_classes = [IsAuthenticated]
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['status', 'project']
    search_fields = ['version_name', 'remark']
    ordering_fields = ['created_at', 'final_amount', 'updated_at']
    
    def get_serializer_class(self):
        if self.action == 'list':
            return QuoteVersionListSerializer
        return QuoteVersionSerializer
    
    def perform_create(self, serializer):
        serializer.save(created_by=self.request.user)
    
    @action(detail=True, methods=['post'])
    def approve(self, request, pk=None):
        quote = self.get_object()
        quote.status = 'approved'
        quote.approved_by = request.user
        quote.approved_at = timezone.now()
        quote.save()
        return Response({'status': 'approved'})
    
    @action(detail=True, methods=['post'])
    def add_item(self, request, pk=None):
        quote = self.get_object()
        serializer = QuoteItemSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save(quote=quote)
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class QuoteItemViewSet(viewsets.ModelViewSet):
    queryset = QuoteItem.objects.all()
    serializer_class = QuoteItemSerializer
    permission_classes = [IsAuthenticated]


class BiddingTaskViewSet(viewsets.ModelViewSet):
    queryset = BiddingTask.objects.all()
    serializer_class = BiddingTaskSerializer
    permission_classes = [IsAuthenticated]
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['status', 'bidding_type', 'project', 'bond_paid']
    search_fields = ['task_name', 'bidding_number', 'purchaser', 'agency']
    ordering_fields = ['deadline', 'created_at', 'updated_at']
    
    def get_serializer_class(self):
        if self.action == 'list':
            return BiddingTaskListSerializer
        return BiddingTaskSerializer
    
    def get_queryset(self):
        queryset = BiddingTask.objects.all()
        deadline_filter = self.request.query_params.get('deadline_filter')
        if deadline_filter == 'upcoming':
            queryset = queryset.filter(deadline__gte=timezone.now(), deadline__lte=timezone.now() + timedelta(days=7))
        elif deadline_filter == 'overdue':
            queryset = queryset.filter(deadline__lt=timezone.now(), status__in=['preparing', 'ongoing'])
        return queryset.select_related('project', 'responsible_person')


class ReviewCommentViewSet(viewsets.ModelViewSet):
    queryset = ReviewComment.objects.all()
    serializer_class = ReviewCommentSerializer
    permission_classes = [IsAuthenticated]
    filter_backends = [DjangoFilterBackend, filters.OrderingFilter]
    filterset_fields = ['review_type', 'result']
    ordering_fields = ['reviewed_at']
    
    def get_serializer_class(self):
        if self.action == 'list':
            return ReviewCommentListSerializer
        return ReviewCommentSerializer
    
    def perform_create(self, serializer):
        serializer.save(reviewer=self.request.user)


class DeliveryDeadlineViewSet(viewsets.ModelViewSet):
    queryset = DeliveryDeadline.objects.all()
    serializer_class = DeliveryDeadlineSerializer
    permission_classes = [IsAuthenticated]
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['status', 'milestone_type', 'project']
    search_fields = ['title', 'description']
    ordering_fields = ['planned_date', 'created_at']
    
    def get_serializer_class(self):
        if self.action == 'list':
            return DeliveryDeadlineListSerializer
        return DeliveryDeadlineSerializer
    
    def get_queryset(self):
        queryset = DeliveryDeadline.objects.all()
        date_filter = self.request.query_params.get('date_filter')
        if date_filter == 'upcoming':
            from datetime import date
            queryset = queryset.filter(planned_date__gte=date.today(), planned_date__lte=date.today() + timedelta(days=14))
        elif date_filter == 'overdue':
            from datetime import date
            queryset = queryset.filter(planned_date__lt=date.today(), status__in=['pending', 'in_progress'])
        return queryset.select_related('project', 'responsible_person')


class WinLossRecordViewSet(viewsets.ModelViewSet):
    queryset = WinLossRecord.objects.all()
    serializer_class = WinLossRecordSerializer
    permission_classes = [IsAuthenticated]
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['result', 'lost_reason']
    search_fields = ['project__name', 'competitor', 'lessons_learned']
    ordering_fields = ['recorded_at', 'final_amount']
    
    def get_serializer_class(self):
        if self.action == 'list':
            return WinLossRecordListSerializer
        return WinLossRecordSerializer
    
    def perform_create(self, serializer):
        serializer.save(recorded_by=self.request.user)


class ActivityLogViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = ActivityLog.objects.all()
    serializer_class = ActivityLogSerializer
    permission_classes = [IsAuthenticated]
    filter_backends = [DjangoFilterBackend, filters.OrderingFilter]
    filterset_fields = ['action', 'user']
    ordering_fields = ['created_at']
    
    def get_queryset(self):
        queryset = ActivityLog.objects.all()
        limit = self.request.query_params.get('limit')
        if limit:
            queryset = queryset[:int(limit)]
        return queryset.select_related('user')


class DashboardViewSet(viewsets.ViewSet):
    permission_classes = [IsAuthenticated]
    
    @action(detail=False, methods=['get'])
    def stats(self, request):
        from datetime import date
        
        total_projects = Project.objects.count()
        active_projects = Project.objects.exclude(status__in=['won', 'lost', 'suspended']).count()
        won_projects = Project.objects.filter(status='won').count()
        lost_projects = Project.objects.filter(status='lost').count()
        total_customers = Customer.objects.count()
        pending_requirements = Requirement.objects.filter(status__in=['draft', 'pending', 'analyzing']).count()
        active_biddings = BiddingTask.objects.filter(status__in=['preparing', 'ongoing', 'submitted', 'evaluating']).count()
        upcoming_deadlines = DeliveryDeadline.objects.filter(
            planned_date__gte=date.today(),
            planned_date__lte=date.today() + timedelta(days=14),
            status__in=['pending', 'in_progress']
        ).count()
        
        pipeline_stats = Project.objects.exclude(status__in=['won', 'lost', 'suspended']).aggregate(
            total=Sum('expected_amount')
        )
        won_stats = WinLossRecord.objects.filter(result='won').aggregate(
            total=Sum('final_amount')
        )
        
        data = {
            'total_projects': total_projects,
            'active_projects': active_projects,
            'won_projects': won_projects,
            'lost_projects': lost_projects,
            'total_customers': total_customers,
            'pending_requirements': pending_requirements,
            'active_biddings': active_biddings,
            'upcoming_deadlines': upcoming_deadlines,
            'total_pipeline_amount': pipeline_stats['total'] or 0,
            'won_amount': won_stats['total'] or 0,
        }
        
        serializer = DashboardStatsSerializer(data)
        return Response(serializer.data)
    
    @action(detail=False, methods=['get'])
    def project_status_stats(self, request):
        stats = []
        for status_code, status_display in Project.STATUS_CHOICES:
            count = Project.objects.filter(status=status_code).count()
            amount = Project.objects.filter(status=status_code).aggregate(
                total=Sum('expected_amount')
            )['total'] or 0
            stats.append({
                'status': status_code,
                'status_display': status_display,
                'count': count,
                'amount': amount
            })
        
        serializer = ProjectStatusStatsSerializer(stats, many=True)
        return Response(serializer.data)
    
    @action(detail=False, methods=['get'])
    def monthly_trend(self, request):
        months = []
        today = timezone.now()
        
        for i in range(5, -1, -1):
            month_start = today.replace(day=1) - relativedelta(months=i)
            month_end = (month_start + relativedelta(months=1)) - timedelta(days=1)
            month_label = month_start.strftime('%Y-%m')
            
            new_projects = Project.objects.filter(
                created_at__gte=month_start,
                created_at__lte=month_end
            ).count()
            
            won_projects = WinLossRecord.objects.filter(
                result='won',
                recorded_at__gte=month_start,
                recorded_at__lte=month_end
            ).count()
            
            won_amount = WinLossRecord.objects.filter(
                result='won',
                recorded_at__gte=month_start,
                recorded_at__lte=month_end
            ).aggregate(total=Sum('final_amount'))['total'] or 0
            
            months.append({
                'month': month_label,
                'new_projects': new_projects,
                'won_projects': won_projects,
                'won_amount': won_amount
            })
        
        serializer = MonthlyTrendSerializer(months, many=True)
        return Response(serializer.data)
    
    @action(detail=False, methods=['get'])
    def recent_activities(self, request):
        activities = ActivityLog.objects.select_related('user').order_by('-created_at')[:10]
        serializer = ActivityLogSerializer(activities, many=True)
        return Response(serializer.data)
    
    @action(detail=False, methods=['get'])
    def upcoming_tasks(self, request):
        from datetime import date
        
        deadlines = DeliveryDeadline.objects.filter(
            planned_date__gte=date.today(),
            planned_date__lte=date.today() + timedelta(days=14),
            status__in=['pending', 'in_progress']
        ).select_related('project').order_by('planned_date')[:5]
        
        biddings = BiddingTask.objects.filter(
            deadline__gte=timezone.now(),
            deadline__lte=timezone.now() + timedelta(days=7),
            status__in=['preparing', 'ongoing']
        ).select_related('project').order_by('deadline')[:5]
        
        return Response({
            'deadlines': DeliveryDeadlineListSerializer(deadlines, many=True).data,
            'biddings': BiddingTaskListSerializer(biddings, many=True).data
        })
