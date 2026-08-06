import unittest
from unittest.mock import Mock
from bookstore.inventory import Inventory
from bookstore.cart import Cart
from bookstore.order_processor import OrderProcessor

# ==========================================
# PRUEBAS DE ACEPTACIÓN (UAT)
# ==========================================

class TestUAT(unittest.TestCase):
    def setUp(self):
        # Configuramos el entorno inicial para cada prueba UAT
        self.inventory = Inventory()
        self.cart = Cart()
        self.mock_payment = Mock()
        self.mock_payment.charge.return_value = True
        self.processor = OrderProcessor(self.inventory, self.mock_payment)

    def test_uat_compra_exitosa_por_cliente(self):
        """Historia de Usuario: Un cliente compra libros exitosamente."""
        self.inventory.add_book("123", "Libro Normal", 20.0, 5)
        self.cart.add_item("123", 2)
        
        result = self.processor.checkout(self.cart)
        
        self.assertEqual(result["status"], "COMPLETED")
        self.assertEqual(result["total_paid"], 40.0)
        self.assertEqual(self.inventory.get_stock("123"), 3)

    def test_uat_compra_rechazada_por_falta_de_stock(self):
        """Historia de Usuario: Compra rechazada porque no hay stock suficiente."""
        self.inventory.add_book("456", "Libro Agotado", 15.0, 1)
        self.cart.add_item("456", 2)
        
        with self.assertRaises(ValueError):
            self.processor.checkout(self.cart)

    def test_uat_compra_con_descuento_exitoso(self):
        """Historia de Usuario: Compra exitosa aplicando un cupón de descuento."""
        # DADO QUE tengo en inventario 'El Principito' con 1 unidad a $10.00
        self.inventory.add_book("111-111", "El Principito", 10.0, 1)
        
        # CUANDO el cliente lo agrega al carrito, aplica el cupón y hace checkout
        self.cart.add_item("111-111", 1)
        self.cart.apply_coupon("DESCUENTO10")
        result = self.processor.checkout(self.cart)
        
        # ENTONCES el cobro final es $9.00 y el stock queda en 0
        self.assertEqual(result["status"], "COMPLETED")
        self.assertEqual(result["total_paid"], 9.0)
        self.assertEqual(self.inventory.get_stock("111-111"), 0)


if __name__ == '__main__':
    unittest.main()