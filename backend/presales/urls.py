from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import (
    CustomerViewSet, ProjectViewSet, RequirementViewSet,
    SolutionDocumentViewSet, QuoteVersionViewSet, QuoteItemViewSet,
    BiddingTaskViewSet, ReviewCommentViewSet, DeliveryDeadlineViewSet,
    WinLossRecordViewSet, ActivityLogViewSet, DashboardViewSet,
    UserViewSet
)

router = DefaultRouter()
router.register(r'users', UserViewSet, basename='users')
router.register(r'customers', CustomerViewSet)
router.register(r'projects', ProjectViewSet)
router.register(r'requirements', RequirementViewSet)
router.register(r'documents', SolutionDocumentViewSet)
router.register(r'quotes', QuoteVersionViewSet)
router.register(r'quote-items', QuoteItemViewSet)
router.register(r'biddings', BiddingTaskViewSet)
router.register(r'reviews', ReviewCommentViewSet)
router.register(r'deadlines', DeliveryDeadlineViewSet)
router.register(r'win-loss', WinLossRecordViewSet)
router.register(r'activities', ActivityLogViewSet, basename='activities')
router.register(r'dashboard', DashboardViewSet, basename='dashboard')

urlpatterns = [
    path('', include(router.urls)),
]
