# Aula 15 • Testes de descontos
Requer Python 3. Na pasta que contém descontos.py, execute:

    python -m unittest -v

No Windows, também é possível usar `py -m unittest -v`. A função recebe o preço em reais e devolve um Decimal com duas casas. Exemplo: calcular_total(500) devolve Decimal('400.00').

Os registros em evidencias/red.txt e evidencias/green.txt mostram a mesma suíte antes e depois da implementação. Para reproduzir Red sem modificar a solução, copie test_descontos.py para uma pasta vazia e copie para ela evidencias/descontos_red.py com o nome descontos.py. Execute o mesmo comando nessa pasta.
