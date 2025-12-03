import re

class Calculator:
    def __init__(self):
        self.precedence = {
            '+': 1,
            '-': 1,
            '*': 2,
            '/': 2
        }

    def calculate(self, expression):
        if not re.match(r"^[\d\s+\-*/().]*$", expression):
            return "Invalid Expression"
        try:
            tokens = self.tokenize(expression)
            if not tokens:
                return "Invalid Expression"
            output_queue = self.infix_to_postfix(tokens)
            result = self.evaluate_postfix(output_queue)
            return result
        except (SyntaxError, TypeError, ValueError, ZeroDivisionError, IndexError):
            return "Invalid Expression"

    def tokenize(self, expression):
        return re.findall(r'(\d+|[+\-*/()])', expression)

    def infix_to_postfix(self, tokens):
        output_queue = []
        operator_stack = []

        for token in tokens:
            if token.isdigit():
                output_queue.append(float(token))
            elif token in self.precedence:
                while (operator_stack and operator_stack[-1] in self.precedence and
                       self.precedence[token] <= self.precedence[operator_stack[-1]]):
                    output_queue.append(operator_stack.pop())
                operator_stack.append(token)
            elif token == '(': 
                operator_stack.append(token)
            elif token == ')':
                while operator_stack and operator_stack[-1] != '(':  
                    output_queue.append(operator_stack.pop())
                operator_stack.pop()  # Pop the '('
        
        while operator_stack:
            output_queue.append(operator_stack.pop())

        return output_queue

    def evaluate_postfix(self, output_queue):
        stack = []
        for token in output_queue:
            if isinstance(token, float):
                stack.append(token)
            else:
                operand2 = stack.pop()
                operand1 = stack.pop()
                if token == '+':
                    stack.append(operand1 + operand2)
                elif token == '-':
                    stack.append(operand1 - operand2)
                elif token == '*':
                    stack.append(operand1 * operand2)
                elif token == '/':
                    stack.append(operand1 / operand2)
        return stack[0]

def calculate(expression):
    calculator = Calculator()
    return calculator.calculate(expression)
