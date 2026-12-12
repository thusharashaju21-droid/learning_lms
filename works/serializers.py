
from rest_framework import serializers

from works.models import Tasks

from datetime import datetime

class TaskSerializer(serializers.ModelSerializer):

    module = serializers.StringRelatedField(read_only=True)

    class Meta:

        model = Tasks

        fields = "__all__"

        read_only_fields = ["id","module","task_number","created_at","updated_at"]

    def validate(self,validated_data):

        submission_date = validated_data.get("submission_date")

        if submission_date<datetime.today().date():

            raise serializers.ValidationError("please enter a valid date")

        return validated_data
        