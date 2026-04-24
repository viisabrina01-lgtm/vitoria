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


# Exemplo de uso
if __name__ == "__main__":
    num = int(input("Digite um número: "))
    if verificar_primo(num):
        print(f"{num} é primo!")
    else:
        print(f"{num} não é primo")