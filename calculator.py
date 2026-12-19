import ast
import operator

ops = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.USub: operator.neg,
    ast.UAdd: operator.pos,
    ast.Pow: operator.pow,
}

def calculator(node):

        if isinstance(node, ast.Constant) and isinstance(node.value, (float, int)):
             return node.value

        if isinstance(node, ast.BinOp) and type(node.op) in ops:
            left = calculator(node.left)
            right = calculator(node.right)

            if isinstance(node.op, ast.Pow) and abs(right) >= 900:
                    raise ValueError("Error.value [2]")
            return ops[type(node.op)](left, right)

        if isinstance(node, ast.UnaryOp) and type(node.op) in ops:
            return ops[type(node.op)](calculator(node.operand))

        raise ValueError("Error.value [3]")

def main():
    while True:

        user = input("> ").strip()

        if not user:
            break

        elif user == "exit":
             break
        
        try:
            tree = ast.parse(user, mode='eval')

            result = calculator(tree.body)
            print(result)

        except ZeroDivisionError:
            print("Error.zerodivision [1]")
        except ValueError as e:
            print(e)
        except SyntaxError:
            print("Error.syntax [1]")

if __name__ == "__main__":
    main()