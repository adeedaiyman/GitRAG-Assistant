import os


def load_code_files(repo_path):

    documents = []

    supported_extensions = (
        ".py",
        ".js",
        ".ts",
        ".jsx",
        ".tsx",
        ".md",
        ".txt"
    )

    for root, dirs, files in os.walk(repo_path):

        # Skip heavy/unnecessary folders
        dirs[:] = [
            d for d in dirs
            if d not in [
                ".git",
                "node_modules",
                "__pycache__",
                "dist",
                "build"
            ]
        ]

        for file in files:

            if file.endswith(supported_extensions):

                file_path = os.path.join(root, file)

                try:

                    with open(
                        file_path,
                        "r",
                        encoding="utf-8"
                    ) as f:

                        content = f.read()

                    documents.append({
                        "path": file_path,
                        "content": content
                    })

                except Exception as e:

                    print(f"Error reading {file_path}: {e}")

    print(f"Documents loaded: {len(documents)}")

    return documents