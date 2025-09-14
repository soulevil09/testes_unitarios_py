import unittest
from test import ano_bissexto, login, palindromo, primo

class TestAnoBissexto(unittest.TestCase):
    def test_ano_bissexto(self):
        self.assertTrue(ano_bissexto(2000))
        self.assertTrue(ano_bissexto(2024))
        self.assertTrue(ano_bissexto(2400))
    
    def test_ano_nao_bissexto(self):
        self.assertFalse(ano_bissexto(2001))
        self.assertFalse(ano_bissexto(2023))
        self.assertFalse(ano_bissexto(2300))

class TestLogin(unittest.TestCase):
    def test_login_correto(self):
        self.assertTrue(login('admin', '1234'))
    
    def test_login_incorreto(self):
        self.assertFalse(login('admin', 'senha'))
        self.assertFalse(login('user', '1234'))
        self.assertFalse(login('user', 'senha'))
        
class TestPalindromo(unittest.TestCase):
    def test_palindromo_correto(self):
        self.assertTrue(palindromo('ovo'))
        self.assertTrue(palindromo('arara'))
        self.assertTrue(palindromo('A man a plan a canal Panama'))

    def test_nao_palindromo(self):
        self.assertFalse(palindromo('python'))
        self.assertFalse(palindromo('casa'))
        self.assertFalse(palindromo('teste'))

class TestPrimo(unittest.TestCase):
    def test_primo(self):
        self.assertTrue(primo(2))
        self.assertTrue(primo(3))
        self.assertTrue(primo(5))

    def test_nao_primo(self):
        self.assertFalse(primo(1))
        self.assertFalse(primo(4))
        self.assertFalse(primo(6))


if __name__ == "__main__":
    unittest.main()