import os


SUPPORTED_EXTENSIONS = (
    ".py",
    ".js",
    ".ts",
    ".md",
    ".txt",
    ".json",
    ".ipynb",
    ".csv",
    ".pdf",
    ".pptx"
)


IGNORE_FOLDERS = [
    "node_modules",
    ".git",
    "__pycache__",
    "venv",
    "dist",
    "build"
]


def load_code_files(repo_path):

    documents = []

    for root, dirs, files in os.walk(repo_path):

        dirs[:] = [
            d for d in dirs
            if d not in IGNORE_FOLDERS
        ]

        for file in files:

            extension = os.path.splitext(file)[1]

            if extension in SUPPORTED_EXTENSIONS:

                file_path = os.path.join(
                    root,
                    file
                )

                try:

                    # ===== TEXT FILES =====
                    if extension not in [
                        ".pdf",
                        ".pptx"
                    ]:

                        with open(
                            file_path,
                            "r",
                            encoding="utf-8",
                            errors="ignore"
                        ) as f:

                            content = f.read()

                    # ===== BINARY FILES =====
                    else:

                        content = (
                            f"Binary file: {file}"
                        )

                    documents.append({
                        "path": file_path,
                        "content": content,
                        "type": "repository"
                    })

                except Exception as e:

                    print(
                        f"Error loading {file_path}: {e}"
                    )

    return documents


# ===== LOAD KNOWLEDGE BASE =====
def load_knowledge_base():

    kb_documents = []

    kb_path = "../knowledge_base"

    if not os.path.exists(kb_path):

        print("Knowledge base folder not found.")

        return kb_documents

    for file in os.listdir(kb_path):

        if file.endswith(".md"):

            file_path = os.path.join(
                kb_path,
                file
            )

            try:

                with open(
                    file_path,
                    "r",
                    encoding="utf-8",
                    errors="ignore"
                ) as f:

                    content = f.read()

                kb_documents.append({
                    "path": file_path,
                    "content": content,
                    "type": "knowledge_base"
                })

            except Exception as e:

                print(
                    f"Error loading KB file {file_path}: {e}"
                )

    return kb_documents