from django.urls import path
from . import views
from django.views.generic import TemplateView

app_name = "web"

urlpatterns = [
    path("", views.indexView.as_view(), name="index"),
    # path("shop/", views.shopView.as_view(), name="shop"),
    # path('coming-soon/', views.coming_soon, name='coming_soon'),
    # path("product-detail/<slug:slug>/",views.ProductDetailView.as_view(),name="product_detail"),
    # path('save-whatsapp-order/', views.save_whatsapp_order, name='save_whatsapp_order'),
    # path('search/', views.search_view, name='search'),
    # path('coming-soon/', views.coming_soon, name='coming_soon'),
    # path('cn/', views.cn, name='cn'),


]