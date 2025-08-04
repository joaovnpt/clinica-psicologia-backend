from rest_framework.viewsets import ModelViewSet
from clinica.models import Consultation
from clinica.serializers import ConsultationSerializer

class ConsultationViewSet(ModelViewSet):
    queryset = Consultation.objects.all()
    serializer_class = ConsultationSerializer