from django.shortcuts import render
from .services import get_gemini_response
from django.views.generic.list import ListView
from .models import Course

def gemini_response(request):
    user_prompt=""
    gemini_response=""
    if request.method=="POST":
        user_prompt=request.POST.get('prompt')
        if user_prompt:
            gemini_response=get_gemini_response(user_prompt)
        
    return render(request,'courses/chat.html',{
       
        'user_prompt':user_prompt,
        'gemini_response':gemini_response
   })
    
    
class MangeCourseListView(ListView):
    model=Course
    template_name='courses/manage/course/list.html'
    
    def get_queryset(self):
        qs=super().get_queryset()
        return qs.filter(owner=self.request.user)
