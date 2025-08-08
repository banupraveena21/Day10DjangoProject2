from django.urls import path
from .views import (
    LeaveListView, LeaveDetailView, LeaveCreateView, LeaveUpdateView,
    LeaveDeleteView, LeaveApproveRejectView,
)

urlpatterns = [
    path('', LeaveListView.as_view(), name='leave_list'),
    path('leave/<int:pk>/', LeaveDetailView.as_view(), name='leave_detail'),
    path('leave/new/', LeaveCreateView.as_view(), name='leave_create'),
    path('leave/<int:pk>/edit/', LeaveUpdateView.as_view(), name='leave_update'),
    path('leave/<int:pk>/delete/', LeaveDeleteView.as_view(), name='leave_delete'),
    path('leave/<int:pk>/approve/', LeaveApproveRejectView.as_view(), name='leave_approve'),
]
