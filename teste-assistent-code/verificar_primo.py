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