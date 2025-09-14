def ano_bissexto(ano):
    if (ano % 400 == 0) or (ano % 4 == 0 and ano % 100 != 0):
        return True 
    else:
        return False

def login (login, senha):
    if login == 'admin' and senha == '1234':
        return True
    else:
        return False

def palindromo(texto):
    texto_limpo = texto.replace(" ","").lower()
    if texto_limpo == texto_limpo[::-1]:
        return True
    else:
        return False
    
def primo(n):
    if n<=1:
        return False
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return False
    return True
    