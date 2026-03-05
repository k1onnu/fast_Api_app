import unittest
import calculator

class TestCalculator(unittest.TestCase):
    """Тесты для базовых операций калькулятора"""
    
    def test_add(self):
        """Тест сложения"""
        self.assertEqual(calculator.add(5, 3), 8)
        self.assertEqual(calculator.add(-1, 1), 0)
        self.assertEqual(calculator.add(2.5, 3.7), 6.2)
    
    def test_subtract(self):
        """Тест вычитания"""
        self.assertEqual(calculator.subtract(10, 4), 6)
        self.assertEqual(calculator.subtract(5, 10), -5)
        self.assertEqual(calculator.subtract(3.5, 1.2), 2.3)
    
    def test_multiply(self):
        """Тест умножения"""
        self.assertEqual(calculator.multiply(6, 7), 42)
        self.assertEqual(calculator.multiply(-2, 3), -6)
        self.assertEqual(calculator.multiply(2.5, 4), 10)
    
    def test_divide(self):
        """Тест деления"""
        self.assertEqual(calculator.divide(15, 3), 5)
        self.assertEqual(calculator.divide(7, 2), 3.5)
        self.assertEqual(calculator.divide(5, 2), 2.5)
        
        # Тест деления на ноль
        with self.assertRaises(ValueError):
            calculator.divide(10, 0)
    
    def test_calculate_basic(self):
        """Тест базовых операций через единый интерфейс"""
        self.assertEqual(calculator.calculate_basic(5, 3, '+'), 8)
        self.assertEqual(calculator.calculate_basic(10, 4, '-'), 6)
        self.assertEqual(calculator.calculate_basic(6, 7, '*'), 42)
        self.assertEqual(calculator.calculate_basic(15, 3, '/'), 5)
        
        # Тест неподдерживаемой операции
        with self.assertRaises(ValueError):
            calculator.calculate_basic(5, 3, '%')


class TestExpressionParser(unittest.TestCase):
    """Тесты для парсера сложных выражений"""
    
    def test_simple_expressions(self):
        """Тест простых выражений без скобок"""
        self.assertEqual(calculator.parse_expression("2+3"), 5)
        self.assertEqual(calculator.parse_expression("10-4"), 6)
        self.assertEqual(calculator.parse_expression("6*7"), 42)
        self.assertEqual(calculator.parse_expression("15/3"), 5)
    
    def test_operator_precedence(self):
        """Тест приоритета операций (*/ перед +-)"""
        self.assertEqual(calculator.parse_expression("2+3*4"), 14)  # 2 + (3*4) = 14
        self.assertEqual(calculator.parse_expression("10-6/2"), 7)  # 10 - (6/2) = 7
        self.assertEqual(calculator.parse_expression("2*3+4*5"), 26)  # (2*3) + (4*5) = 26
    
    def test_expressions_with_parentheses(self):
        """Тест выражений со скобками"""
        self.assertEqual(calculator.parse_expression("(2+3)*4"), 20)
        self.assertEqual(calculator.parse_expression("(10-4)/2"), 3)
        self.assertEqual(calculator.parse_expression("2*(3+4)"), 14)
        self.assertEqual(calculator.parse_expression("(2+3)*(4+5)"), 45)
    
    def test_complex_expressions(self):
        """Тест сложных выражений"""
        # (2+3)*4 + (5-1)/(6-2) = 20 + 4/4 = 21
        expr1 = "(2+3)*4 + (5-1)/(6-2)"
        self.assertEqual(calculator.parse_expression(expr1), 21)
        
        # (10-2)*3 - (8/4) + 5 = 24 - 2 + 5 = 27
        expr2 = "(10-2)*3 - (8/4) + 5"
        self.assertEqual(calculator.parse_expression(expr2), 27)
    
    def test_decimal_numbers(self):
        """Тест выражений с десятичными числами"""
        self.assertEqual(calculator.parse_expression("2.5+3.7"), 6.2)
        self.assertEqual(calculator.parse_expression("(2.5+3.7)*2"), 12.4)
        self.assertAlmostEqual(calculator.parse_expression("10/3"), 3.3333333333333335)
    
    def test_negative_numbers(self):
        """Тест выражений с отрицательными числами"""
        self.assertEqual(calculator.parse_expression("-5+3"), -2)
        self.assertEqual(calculator.parse_expression("10+-5"), 5)  # 10 + (-5) = 5
    
    def test_invalid_expressions(self):
        """Тест некорректных выражений"""
        # Пустое выражение
        with self.assertRaises(ValueError):
            calculator.parse_expression("")
        
        # Деление на ноль
        with self.assertRaises(ValueError):
            calculator.parse_expression("10/0")
        
        # Несбалансированные скобки
        with self.assertRaises(ValueError):
            calculator.parse_expression("(2+3")
        
        with self.assertRaises(ValueError):
            calculator.parse_expression("2+3)")
        
        # Недопустимые символы
        with self.assertRaises(ValueError):
            calculator.parse_expression("2+3a")
    
    def test_whitespace_handling(self):
        """Тест обработки пробелов"""
        self.assertEqual(calculator.parse_expression("2 + 3"), 5)
        self.assertEqual(calculator.parse_expression("  ( 2 + 3 ) * 4  "), 20)
        self.assertEqual(calculator.parse_expression("10-  4"), 6)


if __name__ == '__main__':
    unittest.main(verbosity = 2)