from rest_framework import viewsets, status
from rest_framework.decorators import action, api_view
from rest_framework.response import Response
from rest_framework.reverse import reverse

from .models import ProcessDefinition, ProcessExecution
from .serializers import ProcessDefinitionSerializer, ProcessExecutionSerializer
from .services import ProcessEngine

from django.shortcuts import render

# Documentação da API
def swagger_ui(request):
    return render(request, "docs/swagger.html", {"schema_url": "api/schema/"})

# Endpoint principal da aplicação
@api_view(["GET"])
def api_root(request,format=None):
    return Response(
        {
            "service": "FlowStream Engine API",
            "status": "running",
            "endpoints": {
                "definitions": reverse(
                    "definition-list",
                    request=request,
                    format=format
                ),
                "executions": reverse(
                    "execution-list",
                    request=request,
                    format=format
                )
            },
        }
    )

# Definição de processos
class ProcessDefinitionViewSet(viewsets.ModelViewSet):
    queryset=ProcessDefinition.objects.prefetch_related("steps").all()
    serializer_class=ProcessDefinitionSerializer

# Execução de processos
class ProcessExecutionViewSet(viewsets.ModelViewSet):
    queryset=ProcessExecution.objects.prefetch_related("logs","definition__steps").all()
    serializer_class=ProcessExecutionSerializer

    @action(detail=True,methods=["post"])
    def advance(self,request,pk=None):
        execution=self.get_object()

        # Se falhar ou completar o status do processo de execução
        if execution.status in (
            ProcessExecution.Status.COMPLETED,
            ProcessExecution.Status.FAILED,
        ):
            return Response(
                {"detail": "Processo já finalizado"},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        updated_execution=ProcessEngine.advance_execution(execution)
        serializer=self.get_serializer(updated_execution)
        return Response(
            serializer.data,
            status=status.HTTP_200_OK
        )