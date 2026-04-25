# Análise de Erros - debug.py

## Erros Identificados

### Erro 1: String não fechada - Linha 6
**Localização:** `item1 = float(input(Preço do item 1? ))`

**Causa:** O argumento da função `input()` está sem aspas. Python não consegue interpretar `Preço do item 1?` como uma string.

**Mensagem de Erro:** `SyntaxError: invalid syntax`

**Correção:**
```python
item1 = float(input("Preço do item 1? "))
```

---

### Erro 2: Operação matemática com string - Linha 22
**Localização:** `desconto_cupom = (input("Você tem um cupom de desconto? (Digite o percentual ou 0): "))`

**Causa:** A função `input()` retorna uma string, mas na linha 23 o código tenta usar `desconto_cupom` em uma operação matemática: `desconto = subtotal * (desconto_cupom / 100)`. Strings não podem ser divididas por números inteiros.

**Mensagem de Erro:** `TypeError: unsupported operand type(s) for /: 'str' and 'int'`

**Correção:**
```python
desconto_cupom = float(input("Você tem um cupom de desconto? (Digite o percentual ou 0): "))
```

---

### Erro 3: F-string faltando - Linha 39
**Localização:** `print(" Item 2:        R$ {total_item2:.2f}")`

**Causa:** A string não foi marcada com o prefixo `f`, portanto `{total_item2:.2f}` não será interpretado como uma substituição de variável. O texto será impresso literalmente.

**Resultado:** Mostrará `R$ {total_item2:.2f}` em vez do valor real.

**Correção:**
```python
print(f" Item 2:        R$ {total_item2:.2f}")
```

---

### Erro 4: Indentação incorreta - Linha 42-43
**Localização:**
```python
if desconto_cupom > 0: 
print(f" Desconto ({desconto_cupom:.0f}%): -R$ {desconto:.2f}")
```

**Causa:** A linha `print()` não está indentada corretamente dentro do bloco `if`. Python usa indentação para definir blocos de código.

**Mensagem de Erro:** `IndentationError: expected an indented block`

**Correção:**
```python
if desconto_cupom > 0: 
    print(f" Desconto ({desconto_cupom:.0f}%): -R$ {desconto:.2f}")
```

---

## Resumo dos Erros

| Erro | Tipo | Linha | Solução |
|------|------|-------|---------|
| String sem aspas | SyntaxError | 6 | Adicionar aspas: `"Preço do item 1? "` |
| Operação matemática com string | TypeError | 22 | Converter com `float()` |
| F-string faltando | Lógico | 39 | Adicionar prefixo `f` |
| Indentação incorreta | IndentationError | 42 | Indentar a linha dentro do bloco `if` |

---

## Código Corrigido

Todos os erros foram identificados e corrigidos. O código agora é funcional e executará sem erros.
