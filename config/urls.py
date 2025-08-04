from django.contrib import admin
from django.urls import include, path

from rest_framework.routers import DefaultRouter

from clinica.views import ConsultationViewSet, PatientViewSet

router = DefaultRouter()

router.register(r'consultations', ConsultationViewSet, basename='consultations')
router.register(r'patients', PatientViewSet, basename='patients')
router.register

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', include(router.urls)),
]