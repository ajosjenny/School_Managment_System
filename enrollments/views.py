from django.urls import reverse_lazy
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.db.models import Q
from .models import Enrollment
from .forms import EnrollmentForm

class EnrollmentListView(LoginRequiredMixin, ListView):
    model = Enrollment
    template_name = 'enrollments/list.html'
    context_object_name = 'enrollments'
    paginate_by = 10

    def get_queryset(self):
        queryset = super().get_queryset()
        status = self.request.GET.get('status')
        query = self.request.GET.get('q')
        if status:
            queryset = queryset.filter(status__iexact=status)
        if query:
            queryset = queryset.filter(
                Q(student__first_name__icontains=query) | 
                Q(student__last_name__icontains=query) | 
                Q(subject__name__icontains=query)
            )
        return queryset

class EnrollmentDetailView(LoginRequiredMixin, DetailView):
    model = Enrollment
    template_name = 'enrollments/detail.html'
    context_object_name = 'enrollment'

class EnrollmentCreateView(LoginRequiredMixin, CreateView):
    model = Enrollment
    form_class = EnrollmentForm
    template_name = 'enrollments/form.html'
    success_url = reverse_lazy('enrollment_list')

class EnrollmentUpdateView(LoginRequiredMixin, UpdateView):
    model = Enrollment
    form_class = EnrollmentForm
    template_name = 'enrollments/form.html'
    success_url = reverse_lazy('enrollment_list')

class EnrollmentDeleteView(LoginRequiredMixin, DeleteView):
    model = Enrollment
    template_name = 'enrollments/confirm_delete.html'
    success_url = reverse_lazy('enrollment_list')
