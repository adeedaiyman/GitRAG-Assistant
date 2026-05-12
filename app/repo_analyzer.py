import os


def analyze_repository(documents):

    frameworks = set()
    databases = set()
    deployment = set()
    auth = set()
    frontend = set()
    ai_ml = set()

    routes = []

    for doc in documents:

        content = doc["content"].lower()

        # ===== BACKEND =====
        if "fastapi" in content:
            frameworks.add("FastAPI")

        if "flask" in content:
            frameworks.add("Flask")

        if "express" in content:
            frameworks.add("Express.js")

        if "django" in content:
            frameworks.add("Django")

        # ===== FRONTEND =====
        if "react" in content:
            frontend.add("React")

        if "next" in content:
            frontend.add("Next.js")

        if "vue" in content:
            frontend.add("Vue")

        # ===== DATABASE =====
        if "mongodb" in content or "mongoose" in content:
            databases.add("MongoDB")

        if "postgresql" in content or "psycopg2" in content:
            databases.add("PostgreSQL")

        if "sqlite" in content:
            databases.add("SQLite")

        # ===== AUTH =====
        if "jwt" in content:
            auth.add("JWT Authentication")

        if "oauth" in content:
            auth.add("OAuth")

        # ===== DEPLOYMENT =====
        if "docker" in content:
            deployment.add("Docker")

        if "kubernetes" in content:
            deployment.add("Kubernetes")

        # ===== AI/ML =====
        if "torch" in content:
            ai_ml.add("PyTorch")

        if "sklearn" in content:
            ai_ml.add("Scikit-learn")

        if "transformers" in content:
            ai_ml.add("Transformers")

        # ===== ROUTES =====
        lines = content.split("\n")

        for line in lines:

            if (
                "@app." in line
                or "router." in line
                or "app.get(" in line
                or "app.post(" in line
            ):

                routes.append(line.strip())

    summary = f"""
Repository Analysis:

Frameworks:
{', '.join(frameworks) if frameworks else 'Unknown'}

Frontend:
{', '.join(frontend) if frontend else 'Unknown'}

Databases:
{', '.join(databases) if databases else 'Unknown'}

Authentication:
{', '.join(auth) if auth else 'Unknown'}

Deployment:
{', '.join(deployment) if deployment else 'Unknown'}

AI/ML:
{', '.join(ai_ml) if ai_ml else 'Unknown'}

Detected Routes:
{chr(10).join(routes[:20])}
"""

    return {
        "type": "repo_summary",
        "content": summary,
        "source": "repository_analysis"
    }