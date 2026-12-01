from django.db import models

class ProcessDefinition(models.Model):
    name=models.CharField(max_length=100)
    description=models.TextField()

    def __str__(self) -> str:
        return self.name

# Etapas do processo e seus atributos
class ProcessStep(models.Model):
    class StepType(models.TextChoices):
        TRIGGER="Trigger","Gatilho"
        CONDITION="Condition","Regra Condicional"
        HUMAN_TASK="Human_task","Aprovação Manual"
        AUTOMATED="Automated","Ação Automática"

    definition=models.ForeignKey(ProcessDefinition,related_name="steps",on_delete=models.CASCADE)
    order=models.PositiveIntegerField()
    name=models.CharField(max_length=100)
    step_type=models.CharField(max_length=20,choices=StepType.choices)
    condition_rule=models.JSONField(blank=True,null=True)

    class Meta:
        ordering=["order","id"]

    def __str__(self) -> str:
        return f"{self.order}. {self.name} ({self.step_type})"

# Execução do processo e seus atributos
class ProcessExecution(models.Model):
    class Status(models.TextChoices):
        RUNNING="Running","Em execução"
        COMPLETED="Completed","Concluído"
        FAILED="Failed","Falhou",
        PAUSED="Paused","Pausado"

    definition=models.ForeignKey(ProcessDefinition,on_delete=models.CASCADE)
    status=models.CharField(max_length=20,default=Status.RUNNING,choices=Status.choices)
    payload=models.JSONField(default=dict,null=True,blank=True)
    current_step=models.ForeignKey(ProcessStep,null=True,blank=True,on_delete=models.SET_NULL)
    started_at=models.DateTimeField(auto_now_add=True)

    def __str__(self) -> str:
        return f"Execution #{self.id} - {self.status}"

# Log de execução e seus atributos
class ExecutionLog(models.Model):
    execution=models.ForeignKey(ProcessExecution,related_name="logs",on_delete=models.CASCADE)
    step=models.ForeignKey(ProcessStep,on_delete=models.CASCADE)
    timestamp=models.DateTimeField(auto_now_add=True)
    status_result=models.CharField(max_length=50)

    def __str__(self) -> str:
        return f"Log #{self.id} ({self.status_result})"