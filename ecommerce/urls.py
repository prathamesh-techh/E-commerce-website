from django.urls import path
from ecommerce import views


urlpatterns = [
    # path('admin/', admin.site.urls),
    path('',views.index),
    path('about/',views.about),
    path('contact/',views.contact),
    path('cart/',views.cart),
]