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
    "MongoDB": "mongodb",
    "Git": "git",
    "GitHub": "github",
    "VS Code": "vscode",
    "Visual Studio": "visualstudio",
    "PowerShell": "powershell",
    "Docker": "docker",
    "Azure": "azure",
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
    "Swagger": (
    "https://cdn.jsdelivr.net/gh/devicons/devicon@latest/"
    "icons/swagger/swagger-original.svg"
    ),
    "Azure DevOps": (
        "https://cdn.jsdelivr.net/gh/devicons/devicon@latest/"
        "icons/azuredevops/azuredevops-original.svg"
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
        url = f"https://skillicons.dev/icons?i={SKILL_ICONS[name]}"
        return (
            f'<img src="{url}" height="48" '
            f'alt="{name}" title="{name}"/>'
        )

    elif name in DEVICON_ICONS:
        url = DEVICON_ICONS[name]
        return (
            f'<img src="{url}" height="48" '
            f'alt="{name}" title="{name}"/>'
        )

    elif name in BADGE_ICONS:
        url = BADGE_ICONS[name]
        return (
            f'<img src="{url}" height="28" '
            f'alt="{name}" title="{name}"/>'
        )

    badge_name = quote(name.replace(" ", "_"))
    url = (
        f"https://img.shields.io/badge/{badge_name}"
        "-78BCEB?style=flat&labelColor=101D3A"
    )

    return (
        f'<img src="{url}" height="28" '
        f'alt="{name}" title="{name}"/>'
    )