from django.urls import path
from . import views

urlpatterns = [
    path('', views.EnrollmentListView.as_view(), name='enrollment_list'),
    path('new/', views.EnrollmentCreateView.as_view(), name='enrollment_create'),
    path('<int:pk>/', views.EnrollmentDetailView.as_view(), name='enrollment_detail'),
    path('<int:pk>/edit/', views.EnrollmentUpdateView.as_view(), name='enrollment_edit'),
    path('<int:pk>/delete/', views.EnrollmentDeleteView.as_view(), name='enrollment_delete'),
]
