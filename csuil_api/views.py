from django.shortcuts import render
from django.http import HttpResponse
from rest_framework import generics
from .models import Competition
from .serializers import CompetitionSerializer


def index(request):
    return HttpResponse("Hello!")


class CompetitionListCreate(generics.ListAPIView):
    queryset = Competition.objects.all()
    serializer_class = CompetitionSerializer


class CompetitionDetail(generics.RetrieveAPIView):
    queryset = Competition.objects.all()
    serializer_class = CompetitionSerializer
