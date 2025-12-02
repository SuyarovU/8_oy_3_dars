from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.response import Response 
from rest_framework.viewsets import ModelViewSet
from . import serializers
from . import models
from rest_framework.permissions import IsAuthenticated
from rest_framework.generics import ListAPIView


class HelloView(APIView):
    def get(self, request):
        return Response({"text":"Salom dunyo!"})
    

class TestModelViewset(ModelViewSet):
    permission_classes = [IsAuthenticated]
    serializer_class = serializers.TestSerializer
    queryset = models.Test.objects.all()

    def perform_create(self, serializer):
        serializer.save(creator = self.request.user)


class QuestionCreateApiview(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request, test_pk):
        try:
            test = models.Test.objects.get(pk=test_pk)
        except models.Test.DoesNotExist:
            return Response({"error":"Test not found"})

        question_serializer = serializers.QuestionSerializer(data = request.data)
        question_serializer.is_valid(raise_exception=True)
        question_serializer.save(test = test)

        return Response(question_serializer.data, status=201)
    

class SubmissionApiView(APIView):
    permission_classes=[IsAuthenticated]

    def post(self, request, test_pk):
        try:
            test = models.Test.objects.get(pk=test_pk)
        except:
            return Response({"error":"Test not found"})
        
        serializer = serializers.SubmissionSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializers.save(test=test, user=self.request.user)

        return  Response(serializer.data, status=201)


class SubmissionListView(ListAPIView):
    serializer_class = serializers.SubmissionSerializer
    queryset = models.Submission.objects.all()

