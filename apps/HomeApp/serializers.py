from rest_framework import serializers

class GenderDetectionSerializers(serializers.Serializer):
    image=serializers.FileField()
    face = serializers.CharField(max_length=10000)