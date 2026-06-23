from django.urls import  path
from .views import CarBrandApiview,CarBrandDetailApiView,CarApiview,CarDetailApiView,CommentApiView,CommentDetailApiView

urlpatterns = [
    path('brands/',CarBrandApiview.as_view()),
    path('brands/<int:pk>/',CarBrandDetailApiView.as_view()),

    path('cars/',CarApiview.as_view()),
    path('cars/<int:car_id>/',CarDetailApiView.as_view()),
    path('cars/brands/<int:brand_id>/',CarApiview.as_view()),
    path('cars/<int:car_id>/comments',CommentApiView.as_view()),
    path('cars/<int:car_id>/comments/<int:pk>/',CommentDetailApiView.as_view()),

]