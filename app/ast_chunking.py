import ast
from pathlib import Path


def extract_functions(file_path):

    with open(file_path, "r", encoding="utf-8") as f:
        source_code = f.read()

    tree = ast.parse(source_code)

    chunks = []

    for node in ast.walk(tree):

        if isinstance(node, ast.FunctionDef):

            function_name = node.name

            function_code = ast.get_source_segment(
                source_code,
                node
            )

            chunks.append({
                "type": "function",
                "name": function_name,
                "content": function_code,
                "source": str(file_path)
            })

    return chunks

if __name__ == "__main__":

    chunks = extract_functions(
        "../data/python_repo/auth.py"
    )

    for chunk in chunks:

        print("\nFUNCTION:")
        print(chunk["name"])

        print(chunk["content"])