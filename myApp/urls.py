from django.urls import path
from .views import *
from django.conf import settings
from django.conf.urls.static import static
urlpatterns = [
    path('home/', homePage, name='home'),
    path('', loginPage, name='login'),
    path('signup/', signupPage, name='signup'),
    path('logout/', logoutPage, name='logout'),
    path('changepassword/', changepasswordPage, name='changepassword'),

    path('joblist/', jobPage, name='job'),
    path('addjobs/', addjobPage, name='addjob'),
    path('editjobs/<int:id>/', editjobPage, name='editjob'),
    path('deletejob/<int:id>/', deletejobPage, name='deletejob'),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)