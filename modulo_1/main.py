"""
# PROJETO 1 — PROMPT PACKER (BÁSICO)

## Criar um programa que recebe (via terminal):
- role
- tom de voz
- tarefa
- número máximo de palavras

## Regras obrigatórias:
- O programa deve montar um prompt final usando f-strings, no formato:
  - Role: ...
  - Tom de voz: ...
  - Tarefa: ...
  - Instruções: ...
- O programa deve estimar a quantidade de palavras do prompt final usando a heurística:
  - 1 palavra ≈ 6.11 caracteres
- O programa deve checar se a quantidade estimada de palavras ficou dentro de uma faixa aceitável:
  - entre (máximo de palavras - 10) e (máximo de palavras + 10)

## Esse programa deve retornar:
- prompt final (string)
- quantidade de palavras estimada (float ou int)
- está dentro do intervalo aceitável? (bool)
"""

# recebendo os dados via terminal
role = input("Digite a role: ")
tom_de_voz = input("Digite o tom de voz: ")
tarefa = input("Digite a tarefa: ")
numero_maximo_de_palavras = int(input("Digite o número máximo de palavras: "))

# instruções fixas do prompt
instrucoes = "Pense, sempre, passo a passo para resolver as tarefas solicitadas."

# montando o prompt final usando f-strings
prompt_final = f"Role: {role}\nTom de voz: {tom_de_voz}\nTarefa: {tarefa}\nInstruções: {instrucoes}"

# estimando a quantidade de palavras
quantidade_de_palavras_estimada = len(prompt_final) / 6.11

# checando se a quantidade estimada de palavras ficou dentro de uma faixa aceitável
esta_dentro_do_intervalo_aceitavel = quantidade_de_palavras_estimada >= (numero_maximo_de_palavras - 10) and quantidade_de_palavras_estimada <= (numero_maximo_de_palavras + 10)

# retornando os resultados
print(f"Prompt final: {prompt_final}")
print(f"Quantidade de palavras estimada: {quantidade_de_palavras_estimada}")
print(f"Está dentro do intervalo aceitável: {esta_dentro_do_intervalo_aceitavel}")

