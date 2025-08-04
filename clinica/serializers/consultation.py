from rest_framework.serializers import ModelSerializer
from clinica.models import Consultation

class ConsultationSerializer(ModelSerializer):
    class Meta:
        model = Consultation
        fields = '__all__'
