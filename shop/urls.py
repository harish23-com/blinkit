from django.urls import path
from . import views

urlpatterns = [
    path('',                        views.home,           name='home'),
    path('signup/',                 views.signup,         name='signup'),
    path('login/',                  views.login_view,     name='login'),
    path('logout/',                 views.logout_view,    name='logout'),
    path('cart/',                   views.cart,           name='cart'),
    path('cart/add/<int:product_id>/',    views.add_to_cart,    name='add_to_cart'),
    path('cart/remove/<int:product_id>/', views.remove_from_cart, name='remove_from_cart'),
    path('place-order/',            views.place_order,    name='place_order'),
    path('my-orders/',              views.my_orders,      name='my_orders'),
]
