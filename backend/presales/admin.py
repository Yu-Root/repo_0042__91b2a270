from django.contrib import admin
from .models import (
    Customer, Project, Requirement, SolutionDocument,
    QuoteVersion, QuoteItem, BiddingTask, ReviewComment,
    DeliveryDeadline, WinLossRecord, ActivityLog
)


@admin.register(Customer)
class CustomerAdmin(admin.ModelAdmin):
    list_display = ['name', 'industry', 'scale', 'contact_name', 'contact_phone', 'created_at']
    list_filter = ['industry', 'scale']
    search_fields = ['name', 'contact_name', 'contact_phone', 'contact_email']
    date_hierarchy = 'created_at'


@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ['name', 'customer', 'status', 'priority', 'expected_amount', 'expected_close_date', 'sales_manager']
    list_filter = ['status', 'priority']
    search_fields = ['name', 'description']
    date_hierarchy = 'created_at'
    filter_horizontal = []


@admin.register(Requirement)
class RequirementAdmin(admin.ModelAdmin):
    list_display = ['title', 'project', 'requirement_type', 'priority', 'status', 'created_by', 'created_at']
    list_filter = ['requirement_type', 'status']
    search_fields = ['title', 'description']
    date_hierarchy = 'created_at'


@admin.register(SolutionDocument)
class SolutionDocumentAdmin(admin.ModelAdmin):
    list_display = ['title', 'project', 'doc_type', 'version', 'status', 'created_by', 'created_at']
    list_filter = ['doc_type', 'status']
    search_fields = ['title', 'content']
    date_hierarchy = 'created_at'


class QuoteItemInline(admin.TabularInline):
    model = QuoteItem
    extra = 1


@admin.register(QuoteVersion)
class QuoteVersionAdmin(admin.ModelAdmin):
    list_display = ['version_name', 'project', 'version_number', 'final_amount', 'status', 'created_by', 'created_at']
    list_filter = ['status']
    search_fields = ['version_name', 'remark']
    date_hierarchy = 'created_at'
    inlines = [QuoteItemInline]


@admin.register(BiddingTask)
class BiddingTaskAdmin(admin.ModelAdmin):
    list_display = ['task_name', 'project', 'bidding_type', 'deadline', 'status', 'bond_paid', 'responsible_person']
    list_filter = ['bidding_type', 'status', 'bond_paid']
    search_fields = ['task_name', 'bidding_number', 'purchaser', 'agency']
    date_hierarchy = 'deadline'
    filter_horizontal = ['team_members']


@admin.register(ReviewComment)
class ReviewCommentAdmin(admin.ModelAdmin):
    list_display = ['review_type', 'reviewer', 'result', 'reviewed_at']
    list_filter = ['review_type', 'result']
    date_hierarchy = 'reviewed_at'


@admin.register(DeliveryDeadline)
class DeliveryDeadlineAdmin(admin.ModelAdmin):
    list_display = ['title', 'project', 'milestone_type', 'planned_date', 'status', 'responsible_person']
    list_filter = ['milestone_type', 'status']
    search_fields = ['title', 'description']
    date_hierarchy = 'planned_date'


@admin.register(WinLossRecord)
class WinLossRecordAdmin(admin.ModelAdmin):
    list_display = ['project', 'result', 'final_amount', 'competitor', 'lost_reason', 'recorded_at']
    list_filter = ['result', 'lost_reason']
    search_fields = ['project__name', 'competitor', 'lessons_learned']
    date_hierarchy = 'recorded_at'


@admin.register(ActivityLog)
class ActivityLogAdmin(admin.ModelAdmin):
    list_display = ['user', 'action', 'content_type', 'object_repr', 'created_at']
    list_filter = ['action']
    search_fields = ['object_repr', 'description']
    date_hierarchy = 'created_at'
