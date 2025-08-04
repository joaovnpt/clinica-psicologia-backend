from rest_framework.viewsets import ModelViewSet
from clinica.models import Patient
from clinica.serializers import PatientSerializer

class PatientViewSet(ModelViewSet):
    queryset = Patient.objects.all()
    serializer_class = PatientSerializer