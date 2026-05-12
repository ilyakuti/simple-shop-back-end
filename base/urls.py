from django.urls import path
from .views import homepage, detail_page

urlpatterns = [
    path ('', homepage, name="homepage_url"),
    path ("detail/<int:pk>", detail_page, name="detailpage_url"),
]