import unittest
from unittest.mock import Mock
from bookstore.inventory import Inventory
from bookstore.cart import Cart
from bookstore.order_processor import OrderProcessor

# ==========================================
# PRUEBAS DE INTEGRACIÓN (Integration Tests)
# ==========================================

class TestIntegration(unittest.TestCase):
    def test_cart_and_inventory_integration(self):
        """
        Prueba de Integración: Verifica que la clase Cart y la clase Inventory
        funcionan juntas de forma correcta sin usar mocks para Inventory.
        """
        inventory = Inventory()
        cart = Cart()

        inventory.add_book("123", "Harry Potter", 20.00, 10)
        inventory.add_book("456", "El Principito", 10.00, 5)

        cart.add_item("123", 2)
        cart.add_item("456", 1)

        self.assertEqual(cart.get_total(inventory), 50.00)

    def test_order_processor_integration_with_real_inventory(self):
        """
        Prueba de Integración: Verifica que OrderProcessor y Inventory funcionan juntos.
        """
        inventory = Inventory()
        inventory.add_book("999", "Python Avanzado", 50.00, 5)
        
        cart = Cart()
        cart.add_item("999", 2)

        mock_payment = Mock()
        mock_payment.charge.return_value = True

        processor = OrderProcessor(inventory, mock_payment)

        result = processor.checkout(cart)

        self.assertEqual(result["status"], "COMPLETED")
        self.assertEqual(result["total_paid"], 100.00)
        self.assertEqual(inventory.get_stock("999"), 3)

    def test_order_processor_integration_insufficient_stock_rollback(self):
        """
        Prueba de Integración: Verifica la lógica conjunta cuando hay una falla.
        """
        inventory = Inventory()
        inventory.add_book("A1", "Libro con stock", 10.00, 10)
        inventory.add_book("B2", "Libro sin stock", 15.00, 0)

        cart = Cart()
        cart.add_item("A1", 2)
        cart.add_item("B2", 1)

        mock_payment = Mock()
        processor = OrderProcessor(inventory, mock_payment)

        with self.assertRaisesRegex(ValueError, "Stock insuficiente"):
            processor.checkout(cart)

        self.assertEqual(inventory.get_stock("A1"), 10)
        mock_payment.charge.assert_not_called()

    def test_order_processor_integration_with_discount(self):
        """Prueba de Integración: Verifica que OrderProcessor y Cart apliquen el descuento juntos."""
        inventory = Inventory()
        inventory.add_book("777", "Libro de Prueba", 10.0, 5)
        
        cart = Cart()
        cart.add_item("777", 1)
        cart.apply_coupon("DESCUENTO10")
        
        mock_payment = Mock()
        mock_payment.charge.return_value = True
        
        processor = OrderProcessor(inventory, mock_payment)
        result = processor.checkout(cart)
        
        self.assertEqual(result["total_paid"], 9.0)
        self.assertEqual(inventory.get_stock("777"), 4)


if __name__ == '__main__':
    unittest.main()