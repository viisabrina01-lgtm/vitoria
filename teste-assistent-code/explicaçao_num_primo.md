# Explicação da Função verificar_primo()

## Código Python

```python
def verificar_primo(numero):
    """
    Verifica se um número é primo.
    
    Args:
        numero: O número a ser verificado
        
    Returns:
        True se o número for primo, False caso contrário
    """
    if numero < 2:
        return False
    
    for i in range(2, int(numero ** 0.5) + 1):
        if numero % i == 0:
            return False
    
    return True
```

---

## Explicação Passo a Passo

### 1. Definição da Função
```python
def verificar_primo(numero):
```
- Define uma função chamada `verificar_primo` que recebe um parâmetro `numero`

### 2. Documentação (Docstring)
```python
"""
Verifica se um número é primo.

Args:
    numero: O número a ser verificado
    
Returns:
    True se o número for primo, False caso contrário
"""
```
- Explica o propósito da função, seus parâmetros e retorno

### 3. Verificação de Números Menores que 2
```python
if numero < 2:
    return False
```
- Números menores que 2 (0 e 1) **não são primos** por definição
- Retorna `False` imediatamente

### 4. Loop de Verificação
```python
for i in range(2, int(numero ** 0.5) + 1):
    if numero % i == 0:
        return False
```
- **Por que até a raiz quadrada?** Se um número tem um divisor maior que sua raiz quadrada, o outro divisor correspondente será menor que a raiz quadrada. Não é necessário verificar além disso.
- `range(2, int(numero ** 0.5) + 1)` gera números de 2 até a raiz quadrada do número
- `numero % i == 0` verifica se `i` divide `numero` sem resto (é divisor)
- Se encontrar qualquer divisor, retorna `False` (não é primo)

### 5. Retorno Final
```python
return True
```
- Se o loop terminar sem encontrar nenhum divisor, o número é primo
- Retorna `True`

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