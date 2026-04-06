from rest_framework import serializers, generics
from .models import AboutProfile


class AboutProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model = AboutProfile
        fields = '__all__'


class AboutProfileView(generics.RetrieveAPIView):
    """Returns the single portfolio owner profile."""
    serializer_class = AboutProfileSerializer

    def get_object(self):
        return AboutProfile.objects.first()
