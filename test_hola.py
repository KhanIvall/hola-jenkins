import unittest
from hola import saludar

class TestHola(unittest.TestCase):

	def test_saludo(self):
		selfassertEqual(
			saludar(),
			"Hola Mundo desde DevSecOps"
		)

if _name_ == "_main_":
	unittest.main()

