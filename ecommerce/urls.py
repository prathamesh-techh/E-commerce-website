from django.urls import path
from ecommerce import views
from ecommerce.forms import MyPasswordChangeForm , MySetPasswordForm, MyPasswordResetForm
from django.contrib.auth import views as auth_view


urlpatterns = [
    # path('admin/', admin.site.urls),
    path('',views.index),
    path('about/',views.about),
    path('contact/',views.contact),
    path('shop/<slug:val>',views.CategoryView.as_view(),name="category"),
    path('product-detail/<int:pk>',views.ProductDetail.as_view(),name="product"),
    path('profile/', views.ProfileView.as_view(), name='profile'),
    path('address/', views.address, name='address'),
    path('update/<int:pk>', views.updateAddress.as_view(), name='updateAddress'),
    path('add-to-cart/', views.add_to_cart, name='add-to-cart'),
    path('cart/',views.cart,name="showcart"),
    path('pluscart/',views.plus_cart),
    path('minuscart/',views.minus_cart),
    path('removecart/',views.remove_cart),
    path('checkout/',views.checkout.as_view(),name="checkout"),
    path('paymentdone/',views.payment_done,name="paymentdone"),
    path('orders/',views.orders,name="orders"),
 


    path('passwordchange/', auth_view.PasswordChangeView.as_view(template_name='ecommerce/changepassword.html',form_class=MyPasswordChangeForm, success_url='/passwordchangedone'), name='passwordchange'),
    

    path('passwordchangedone/',auth_view.PasswordChangeDoneView.as_view(template_name='ecommerce/passwordchangedone.html'),name='passwordchangedone'),

    #password resetting
    path('password-reset/',auth_view.PasswordResetView.as_view(template_name='ecommerce/password_reset.html'  ,form_class=MyPasswordResetForm), name= 'password_reset'),

    path('password-reset/done/',auth_view.PasswordResetDoneView.as_view(template_name='ecommerce/password_reset_done.html'),name='password_reset_done'),

    path('password-reset-confirm/<uidb64>/<token>/', auth_view.PasswordResetConfirmView.as_view(template_name='ecommerce/password_reset_confirm.html',form_class=MySetPasswordForm ), name='password_reset_confirm'),
                                                            
    path('password-reset-complete/', auth_view.PasswordResetCompleteView.as_view(template_name='ecommerce/password_reset_complete.html'), name='password_reset_complete'),
    ]
