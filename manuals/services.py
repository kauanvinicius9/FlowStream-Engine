from .models import ProcessExecution, ExecutionLog, ProcessStep

class ProcessEngine:
    @staticmethod
    def evaluate_condition(rule: dict | None,payload: dict | None) -> bool:
        # Se não tiver regra, passa direto
        if not rule:
            return True

        data=payload or {}
        field_name=rule.get("field")
        op=rule.get("op")
        target_value=rule.get("val")

        # Se o valor for nulo, não valida
        if not field_name or field_name not in data:
            return False

        field_value=data.get(field_name)
        if field_value is None:
            return False

        # Comparação numérica, pra garantir que são números de verdade
        if op in (">", "<"):
            if not isinstance(field_value, (int,float)) or not isinstance(target_value, (int,float)):
                return False

            if isinstance(field_value, bool) or isinstance(target_value,bool):
                return False
            return field_value > target_value if op == ">" else field_value < target_value

        if op == "==":
            return field_value == target_value
        return False

    @classmethod
    def advance_execution(cls, execution: ProcessExecution) -> ProcessExecution:
        # Todos os passos do fluxo na ordem certa
        steps=list(execution.definition.steps.all().order_by("order", "id"))

        if not steps:
            execution.status=ProcessExecution.Status.COMPLETED
            execution.save(update_fields=["status"])
            return execution
            
        current=execution.current_step
        next_step: ProcessStep | None = None

        if current is None:
            next_step=steps[0]

        else:
            step_ids=[s.id for s in steps]
            if current.id in step_ids:
                current_index=step_ids.index(current.id)
                if current_index + 1 < len(steps):
                    next_step=steps[current_index + 1]

            else:
                next_step=steps[0]

        # Termina o processo se não sobrar mais nenhum passo
        if next_step is None:
            execution.status=ProcessExecution.Status.COMPLETED
            execution.save(update_fields=["status"])
            return execution

        if next_step.step_type==ProcessStep.StepType.CONDITION:
            passed=cls.evaluate_condition(next_step.condition_rule,execution.payload)
            status_result="Condition_Passed" if passed else "Condition_Failed"
            execution.current_step=next_step

            if not passed:
                execution.status=ProcessExecution.Status.FAILED
                execution.save(update_fields=["current_step","status"])
            else:
                execution.save(update_fields=["current_step"])

        else:
            status_result="Step_Executed"
            execution.current_step=next_step
            execution.save(update_fields=["current_step"])

        # Registro do que aconteceu
        ExecutionLog.objects.create(
            execution=execution,
            step=next_step,
            status_result=status_result
        )

        return execution