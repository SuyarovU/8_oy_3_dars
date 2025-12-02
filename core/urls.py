from django.urls import path, include
from . import views
from rest_framework.routers import DefaultRouter
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView


router = DefaultRouter()
router.register('tests', views.TestModelViewset)

urlpatterns = [
    path('hello/', views.HelloView.as_view()),
    path('api/', include(router.urls)),
    path('api/login/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('api/login/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    path('api/tests/<int:test_pk>/questions/', views.QuestionCreateApiview.as_view(), name="question-post"),
    path('api/tests/<int:test_pk>/submission/', views.SubmissionApiView.as_view(), name="submission-post"),
    path('api/submissions/', views.SubmissionListView.as_view(), name="submission-list")
]
