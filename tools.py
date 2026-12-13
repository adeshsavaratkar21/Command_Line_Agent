
import ast
import operator

OPERATORS = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.Mod: operator.mod
}


def calculate_node(node):

    if isinstance(node, ast.Constant):
        if type(node.value) not in (int, float):
            raise ValueError("Only numbers allowed")
        return node.value

    if isinstance(node, ast.BinOp):
        left = calculate_node(node.left)
        right = calculate_node(node.right)

        operation = OPERATORS.get(type(node.op))

        if operation is None:
            raise ValueError("Operation not allowed")

        return operation(left, right)

    raise ValueError("Invalid expression")


def calculator(expression):

    try:
        tree = ast.parse(expression, mode="eval")
        return calculate_node(tree.body)

    except (ValueError, TypeError, SyntaxError,
            ZeroDivisionError) as error:
        return f"Error: {error}"

from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent


def read_file():

    file_path = BASE_DIR / "notes.txt"

    try:
        if file_path.stat().st_size > 100_000:
            return "File is too large."

        content = file_path.read_text(encoding="utf-8")

        return content

    except FileNotFoundError:
        return "Error: notes.txt not found."

    except OSError:
        return "Error: Could not read the file."