from urllib.parse import quote


SKILL_ICONS = {
    "C#": "cs",
    "Java": "java",
    "JavaScript": "js",
    "Python": "python",
    "HTML5": "html",
    "CSS3": "css",
    ".NET": "dotnet",
    "FastAPI": "fastapi",
    "Swagger": "swagger",
    "MongoDB": "mongodb",
    "Git": "git",
    "GitHub": "github",
    "VS Code": "vscode",
    "Visual Studio": "visualstudio",
    "PowerShell": "powershell",
    "Docker": "docker",
    "Azure": "azure",
    "Azure DevOps": "azuredevops",
}


DEVICON_ICONS = {
    "SQL Server": (
        "https://upload.wikimedia.org/wikipedia/commons/"
        "thumb/4/41/Microsoft_SQL_Server_2025_icon.svg/"
        "250px-Microsoft_SQL_Server_2025_icon.svg.png"
    ),
    "ASP.NET Core": (
        "https://cdn.jsdelivr.net/gh/devicons/devicon/"
        "icons/dotnetcore/dotnetcore-original.svg"
    ),
}


BADGE_ICONS = {
    "OpenAI": (
        "https://img.shields.io/badge/OpenAI-412991"
        "?style=for-the-badge&logo=openai&logoColor=white"
    ),
    "Claude": (
        "https://img.shields.io/badge/Claude-D97757"
        "?style=for-the-badge&logo=claude&logoColor=white"
    ),
    "REST API": (
        "https://img.shields.io/badge/REST_API-78BCEB"
        "?style=for-the-badge&labelColor=101D3A"
    ),
}


def make_icon(name):
    if name in SKILL_ICONS:
        identifier = SKILL_ICONS[name]

        return (
            f'<img src="https://skillicons.dev/icons?i={identifier}" '
            f'height="48" alt="{name}" title="{name}"/>'
        )

    if name in DEVICON_ICONS:
        return (
            f'<img src="{DEVICON_ICONS[name]}" '
            f'height="48" alt="{name}" title="{name}"/>'
        )

    if name in BADGE_ICONS:
        return (
            f'<img src="{BADGE_ICONS[name]}" '
            f'height="28" alt="{name}" title="{name}"/>'
        )

    badge_name = quote(name.replace(" ", "_"))

    return (
        f'<img src="https://img.shields.io/badge/{badge_name}'
        f'-78BCEB?style=for-the-badge&labelColor=101D3A" '
        f'alt="{name}" title="{name}"/>'
    )