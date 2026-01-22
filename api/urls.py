from django.urls import path, include
from . import views
from rest_framework.routers import DefaultRouter

router = DefaultRouter()
router.register("employees", views.EmployeeViewset, basename="employee")
urlpatterns = [
    path("students/", views.studentsView),
    path("students/<int:pk>", views.studentDetailsView),
    # path("employees/", views.Employees.as_view()),
    # path("employees/<int:pk>/", views.EmployeeDetail.as_view()),
    # using Router way
    path("", include(router.urls)),
    # blogs app urls
    path("blogs/", views.BlogsView.as_view()),
    path("comments/", views.CommentsView.as_view()),
    # blogs primary key based operations
    path("blogs/<int:pk>/", views.BlogDetailView.as_view()),
    path("comments/<int:pk>/", views.CommentDetailView.as_view()),
]
