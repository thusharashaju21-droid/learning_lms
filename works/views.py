from django.shortcuts import render,get_object_or_404

from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.authentication import TokenAuthentication
from rest_framework.generics import RetrieveAPIView,UpdateAPIView,DestroyAPIView

from works.models import Tasks
from works.serializers import TaskSerializer
from works.permissions import TaskTrainerOnly,TaskTrainerOnlyRUD

from units.models import Modules

class TaskCreateView(APIView):

    authentication_classes = [TokenAuthentication]
    permission_classes = [TaskTrainerOnly]

    def post(self,request,pk=None):

        form_data = request.data

        serializer_instance = TaskSerializer(data=form_data)

        instance = get_object_or_404(Modules,id=pk)

        self.check_object_permissions(request,instance)

        if serializer_instance.is_valid():

            serializer_instance.save(module=instance)

            return Response(data=serializer_instance.data)

        else:

            return Response(data=serializer_instance.errors)

class TaskRetrieveUpdateDeleteView(RetrieveAPIView,UpdateAPIView,DestroyAPIView):

    authentication_classes = [TokenAuthentication]
    permission_classes = [TaskTrainerOnlyRUD]

    serializer_class = TaskSerializer
    queryset = Tasks.objects.all()