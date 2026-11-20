# Linux Environment Support 

## OpenPBS 

### Processing queues for job submission 


1. **workq** – Fila padrão para jobs de processamento em lote.

1. **lowpriworkq** – Fila para jobs de processamento em lote com baixa prioridade de execução.

1. **iworkq** – Fila para jobs interativos, limitada a 2 horas em qualquer servidor, destinada à depuração.

1. **dworkq** – Fila para jobs interativos, limitada a 40 horas, disponível apenas em servidores com até 2 GPUs RTX 3070, destinada ao desenvolvimento.



## Python Environment 

### Creating a Python environment 

`` python3 -m venv venv-python-project-name ``


### Submitting a job

`` qsub script-name.script ``




