from rest_framework import serializers

class GenderDetectionSerializers(serializers.Serializer):
    image=serializers.FileField()