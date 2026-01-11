from rest_framework.routers import DefaultRouter
#from .views import ReviewsViewSet

router = DefaultRouter()
#router.register(r'reviews', ReviewsViewSet, basename='reviews')

urlpatterns = router.urls