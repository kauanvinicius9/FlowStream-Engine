from django.urls import path,include
from rest_framework.routers import DefaultRouter
from manuals.views import ProcessDefinitionViewSet,ProcessExecutionViewSet,api_root
from drf_spectacular.views import SpectacularAPIView,SpectacularRedocView,SpectacularSwaggerView

router=DefaultRouter()
router.register(r"definitions",ProcessDefinitionViewSet,basename="definition")
router.register(r"executions",ProcessExecutionViewSet,basename="execution")

urlpatterns=[
    path("api/",include(router.urls)),
    path("api/schemas",SpectacularAPIView.as_view(),name="schema"),
    path("docs/",SpectacularSwaggerView.as_view(url_name="schema"),name="swagger-ui"),
    path("redoc/",SpectacularRedocView.as_view(url_name="schema"),name="redoc"),
    path("",api_root, name="api-root"),
]
