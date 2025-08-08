from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.views.generic import (
    ListView, DetailView, CreateView, UpdateView, DeleteView
)
from django.urls import reverse_lazy
from .models import LeaveRequest

class LeaveListView(LoginRequiredMixin, ListView):
    model = LeaveRequest
    template_name = 'leave/leave_list.html'

    def get_queryset(self):
        user = self.request.user
        if user.is_staff or user.is_superuser:
            return LeaveRequest.objects.all()
        return LeaveRequest.objects.filter(employee=user)


class LeaveDetailView(LoginRequiredMixin, UserPassesTestMixin, DetailView):
    model = LeaveRequest
    template_name = 'leave/leave_detail.html'

    def test_func(self):
        leave = self.get_object()
        user = self.request.user
        return user == leave.employee or user.is_staff or user.is_superuser


class LeaveCreateView(LoginRequiredMixin, CreateView):
    model = LeaveRequest
    fields = ['reason']
    template_name = 'leave/leave_form.html'
    success_url = reverse_lazy('leave_list')

    def form_valid(self, form):
        form.instance.employee = self.request.user
        return super().form_valid(form)


class LeaveUpdateView(LoginRequiredMixin, UserPassesTestMixin, UpdateView):
    model = LeaveRequest
    fields = ['reason']
    template_name = 'leave/leave_form.html'
    success_url = reverse_lazy('leave_list')

    def test_func(self):
        leave = self.get_object()
        user = self.request.user
        return user == leave.employee


class LeaveDeleteView(LoginRequiredMixin, UserPassesTestMixin, DeleteView):
    model = LeaveRequest
    template_name = 'leave/leave_confirm_delete.html'
    success_url = reverse_lazy('leave_list')

    def test_func(self):
        leave = self.get_object()
        user = self.request.user
        return user == leave.employee or user.is_superuser


class LeaveApproveRejectView(LoginRequiredMixin, UserPassesTestMixin, UpdateView):
    model = LeaveRequest
    fields = ['status']
    template_name = 'leave/leave_approve.html'
    success_url = reverse_lazy('leave_list')

    def test_func(self):
        user = self.request.user
        return user.is_staff or user.is_superuser

