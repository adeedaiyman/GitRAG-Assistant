from tree_sitter import Language, Parser
import tree_sitter_javascript as tsjs


JS_LANGUAGE = Language(tsjs.language())

parser = Parser(JS_LANGUAGE)


def extract_js_functions(file_path):

    with open(file_path, "r", encoding="utf-8") as f:
        source_code = f.read()

    tree = parser.parse(bytes(source_code, "utf8"))

    root_node = tree.root_node

    chunks = []

    def traverse(node):

        # Function declarations
        if node.type == "function_declaration":

            function_name_node = node.child_by_field_name("name")

            function_name = (
                function_name_node.text.decode("utf8")
                if function_name_node
                else "anonymous"
            )

            function_code = source_code[
                node.start_byte:node.end_byte
            ]

            chunks.append({
                "type": "function",
                "name": function_name,
                "content": function_code,
                "source": file_path
            })

        # Arrow functions / variable functions
        elif node.type == "lexical_declaration":

            declaration_text = source_code[
                node.start_byte:node.end_byte
            ]

            # Only keep actual arrow functions
            if "=>" in declaration_text:
                function_code = declaration_text

                chunks.append({
                    "type": "arrow_function",
                    "name": "variable_function",
                    "content": function_code,
                    "source": file_path
                })


        for child in node.children:
            traverse(child)

    traverse(root_node)

    return chunks

if __name__ == "__main__":
    chunks = extract_js_functions(
        "../data/js_repo/auth.js"
    )

    for chunk in chunks:

        print("\nTYPE:", chunk["type"])
        print("NAME:", chunk["name"])
        print(chunk["content"])



