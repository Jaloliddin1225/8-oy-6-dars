from rest_framework.generics import ListCreateAPIView,RetrieveUpdateDestroyAPIView,CreateAPIView
from .models import Car,CarBrand,Comment
from .serializers import CarSerializer,CarBrandSerializer,CommentSerializer
from .permissions import MyIsAuthenticatedOrReadONly
from rest_framework.permissions import DjangoModelPermissions, DjangoModelPermissionsOrAnonReadOnly


# Create your views here.

class CarBrandApiview(ListCreateAPIView):
    queryset =CarBrand.objects.all()
    serializer_class = CarBrandSerializer
    permission_classes = [MyIsAuthenticatedOrReadONly]



class CarBrandDetailApiView(RetrieveUpdateDestroyAPIView):
    queryset = CarBrand.objects.all()
    serializer_class = CarBrandSerializer


class CarApiview(ListCreateAPIView):
    serializer_class = CarSerializer
    # permission_classes = [DjangoModelPermissions]

    def get_queryset(self):
        brand_id =self.kwargs.get('brand_id')
        if brand_id:
            return Car.objects.filter(brand_id = brand_id)
        return Car.objects.all()


class CarDetailApiView(RetrieveUpdateDestroyAPIView):
    queryset = Car.objects.all()
    serializer_class = CarSerializer
    lookup_url_kwarg = 'car_id'


class CommentApiView(ListCreateAPIView):
    queryset = Comment.objects.all()
    serializer_class = CommentSerializer
    permission_classes = [MyIsAuthenticatedOrReadONly]

    def perform_create(self, serializer):
        serializer.validated_data['user'] = self.request.user
        serializer.validated_data['car_id'] = self.kwargs.get('car_id')
        serializer.save()

class CommentDetailApiView(RetrieveUpdateDestroyAPIView):
    queryset = Comment.objects.all()
    serializer_class = CommentSerializer
    permission_classes = [MyIsAuthenticatedOrReadONly]


