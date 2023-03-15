from django.urls import path
from authentication import views


urlpatterns = [
    path('signup/',views.signup),
    path('handlelogin/',views.handlelogin),
    path('handlelogout/',views.handlelogout),
    path('activate/<uidb64>/<token>',views.ActivateAccountView.as_view(),name='activate'),
  
]
