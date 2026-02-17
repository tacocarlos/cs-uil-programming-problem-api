from csuil_api.views import CompetitionListCreate, CompetitionDetail
from django.urls import path
from . import views

urlpatterns = [
    path("", views.index, name="index"),
    path("/comp/", CompetitionListCreate.as_view(), name="competition-list"),
    path("/comp/<int:pk>", CompetitionDetail.as_view(), name="competition-detail"),
]
