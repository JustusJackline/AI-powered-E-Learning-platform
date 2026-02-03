from django.urls import path
from courses import views

urlpatterns = [
    path('chat/',views.gemini_response,name='gemini_response')
]
