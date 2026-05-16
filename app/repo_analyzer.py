import os
from collections import Counter


def analyze_repository(documents):

    total_files = len(documents)

    file_names = []
    extensions = []

    technologies = set()

    requirements_found = False
    package_json_found = False
    dockerfile_found = False
    readme_found = False

    for doc in documents:

        path = doc["path"]

        filename = os.path.basename(path)

        file_names.append(filename)

        extension = os.path.splitext(filename)[1]

        if extension:
            extensions.append(extension)

        lower_path = path.lower()

        # ===== IMPORTANT FILES =====
        if "requirements.txt" in lower_path:
            requirements_found = True

        if "package.json" in lower_path:
            package_json_found = True

        if "dockerfile" in lower_path:
            dockerfile_found = True

        if "readme.md" in lower_path:
            readme_found = True

        # ===== DETECT TECHNOLOGIES =====
        content = doc["content"].lower()

        if "streamlit" in content:
            technologies.add("Streamlit")

        if "fastapi" in content:
            technologies.add("FastAPI")

        if "flask" in content:
            technologies.add("Flask")

        if "pandas" in content:
            technologies.add("Pandas")

        if "numpy" in content:
            technologies.add("NumPy")

        if "tensorflow" in content:
            technologies.add("TensorFlow")

        if "torch" in content:
            technologies.add("PyTorch")

    # ===== FILE TYPE COUNTS =====
    extension_counts = Counter(extensions)

    # ===== BUILD SUMMARY =====
    summary = f"""
Repository Analysis Summary

Total Files: {total_files}

Repository File Inventory:
"""

    for file in file_names:
        summary += f"- {file}\n"

    summary += "\nFile Type Distribution:\n"

    for ext, count in extension_counts.items():
        summary += f"- {ext}: {count} files\n"

    # ===== IMPORTANT FILES =====
    summary += "\nImportant Repository Metadata:\n"

    if requirements_found:
        summary += "- requirements.txt found\n"
    else:
        summary += "- No requirements.txt found\n"

    if package_json_found:
        summary += "- package.json found\n"
    else:
        summary += "- No package.json found\n"

    if dockerfile_found:
        summary += "- Dockerfile found\n"
    else:
        summary += "- No Dockerfile found\n"

    if readme_found:
        summary += "- README.md found\n"
    else:
        summary += "- No README.md found\n"

    # ===== TECHNOLOGIES =====
    if technologies:

        summary += "\nDetected Technologies:\n"

        for tech in technologies:
            summary += f"- {tech}\n"

    return {
        "type": "repo_summary",
        "content": summary,
        "source": "repository_analysis"
    }