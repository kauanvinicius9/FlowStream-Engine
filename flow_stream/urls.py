from django.urls import path, include
from manuals.views import ProcessDefinitionViewSet, ProcessExecutionViewSet, api_root
from rest_framework.routers import DefaultRouter

router=DefaultRouter()
router.register(r"definitions", ProcessDefinitionViewSet,basename="definition")
router.register(r"executions",ProcessExecutionViewSet,basename="execution")

urlpatterns=[
    path("api/", include(router.urls)),
    path("", api_root, name="api-root"),
]
