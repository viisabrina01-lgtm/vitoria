# Explicação da Função verificar_primo()

## Código Python

```python
from typing import Union

def verificar_primo(numero: int) -> bool:
    """
    Verifica se um número é primo.

    Um número primo é um número natural maior que 1 que não tem divisores positivos
    além de 1 e ele mesmo.

    Args:
        numero (int): O número a ser verificado.

    Returns:
        bool: True se o número for primo, False caso contrário.

    Raises:
        ValueError: Se o número não for um inteiro positivo.
    """
    if not isinstance(numero, int) or numero < 0:
        raise ValueError("O número deve ser um inteiro não negativo.")
    
    if numero < 2:
        return False
    
    for divisor in range(2, int(numero ** 0.5) + 1):
        if numero % divisor == 0:
            return False
    
    return True

def main() -> None:
    """
    Função principal para executar o programa.
    """
    try:
        num_str = input("Digite um número: ")
        num = int(num_str)
        if verificar_primo(num):
            print(f"{num} é primo!")
        else:
            print(f"{num} não é primo.")
    except ValueError as e:
        print(f"Erro: {e}. Por favor, digite um número inteiro válido.")

if __name__ == "__main__":
    main()
```

---

## Explicação Passo a Passo

### 1. Importações
```python
from typing import Union
```
- Importa tipos para anotações de tipo, melhorando a legibilidade e permitindo verificação estática de tipos.

### 2. Definição da Função
```python
def verificar_primo(numero: int) -> bool:
```
- Define uma função chamada `verificar_primo` que recebe um parâmetro `numero` do tipo `int` e retorna um `bool`.
- Usa anotações de tipo para indicar os tipos de entrada e saída.

### 3. Documentação (Docstring)
```python
"""
Verifica se um número é primo.

Um número primo é um número natural maior que 1 que não tem divisores positivos
além de 1 e ele mesmo.

Args:
    numero (int): O número a ser verificado.

Returns:
    bool: True se o número for primo, False caso contrário.

Raises:
    ValueError: Se o número não for um inteiro positivo.
"""
```
- Explica o propósito da função, seus parâmetros, retorno e possíveis exceções.
- Segue o padrão Google ou NumPy para docstrings.

### 4. Validação de Entrada
```python
if not isinstance(numero, int) or numero < 0:
    raise ValueError("O número deve ser um inteiro não negativo.")
```
- Verifica se o número é um inteiro não negativo.
- Lança uma exceção `ValueError` se a entrada for inválida, seguindo o princípio de "fail fast".

### 5. Verificação de Números Menores que 2
```python
if numero < 2:
    return False
```
- Números menores que 2 (0, 1 e negativos) **não são primos** por definição.
- Retorna `False` imediatamente.

### 6. Loop de Verificação
```python
for divisor in range(2, int(numero ** 0.5) + 1):
    if numero % divisor == 0:
        return False
```
- **Por que até a raiz quadrada?** Se um número tem um divisor maior que sua raiz quadrada, o outro divisor correspondente será menor que a raiz quadrada. Não é necessário verificar além disso.
- `range(2, int(numero ** 0.5) + 1)` gera números de 2 até a raiz quadrada do número.
- `numero % divisor == 0` verifica se `divisor` divide `numero` sem resto (é divisor).
- Se encontrar qualquer divisor, retorna `False` (não é primo).
- Usa `divisor` como nome de variável mais descritivo.

### 7. Retorno Final
```python
return True
```
- Se o loop terminar sem encontrar nenhum divisor, o número é primo.
- Retorna `True`.

### 8. Função Main
```python
def main() -> None:
    """
    Função principal para executar o programa.
    """
    try:
        num_str = input("Digite um número: ")
        num = int(num_str)
        if verificar_primo(num):
            print(f"{num} é primo!")
        else:
            print(f"{num} não é primo.")
    except ValueError as e:
        print(f"Erro: {e}. Por favor, digite um número inteiro válido.")
```
- Separa a lógica de execução em uma função `main` para melhor organização.
- Usa `try-except` para capturar erros de conversão de entrada e exceções da função.
- Fornece mensagens de erro amigáveis ao usuário.

### 9. Execução Condicional
```python
if __name__ == "__main__":
    main()
```
- Garante que o código seja executado apenas quando o script for chamado diretamente, não quando importado como módulo.

---

## Exemplo de Execução

| Número | Resultado | Motivo |
|--------|-----------|--------|
| 1      | False     | Números < 2 não são primos |
| 2      | True      | Só divisível por 1 e 2 |
| 4      | False     | Divisível por 2 |
| 7      | True      | Só divisível por 1 e 7 |
| 9      | False     | Divisível por 3 |

---

## Complexidade

- **Tempo:** O(√n) - porque verificamos apenas até a raiz quadrada
- **Espaço:** O(1) - usamos apenas espaço constante