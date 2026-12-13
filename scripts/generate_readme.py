import json
from pathlib import Path
from string import Template

from scripts.formatters import format_icons, format_list


ROOT_DIR = Path(__file__).resolve().parent.parent

DATA_FILE = ROOT_DIR / "data" / "profile.json"
TEMPLATE_FILE = ROOT_DIR / "templates" / "README.template.md"
OUTPUT_FILE = ROOT_DIR / "README.md"


def load_profile():
    with open(DATA_FILE, "r", encoding="utf-8") as file:
        return json.load(file)


def generate_readme():
    profile = load_profile()

    with open(TEMPLATE_FILE, "r", encoding="utf-8") as file:
        template_content = file.read()

    technologies = profile["technologies"]
    experience = profile["experience"][0]

    data = {
        "about": format_list(profile["about"]),
        "language_icons": format_icons(technologies["languages"]),
        "frontend_icons": format_icons(technologies["frontend"]),
        "backend_icons": format_icons(technologies["backend"]),
        "api_icons": format_icons(technologies["api"]),
        "database_icons": format_icons(technologies["database"]),
        "tool_icons": format_icons(technologies["tools"]),
        "ai_icons": format_icons(technologies["ai"]),
        "experience_role": experience["role"],
        "company": experience["company"],
        "experience_start": experience["start"],
        "experience_description": experience["description"],
        "learning_list": format_list(profile["currently_learning"]),
        "interests": format_list(profile["interests"]),
    }

    readme = Template(template_content).substitute(data)

    OUTPUT_FILE.write_text(readme, encoding="utf-8")

    print("README generated successfully!")
    print(f"Location: {OUTPUT_FILE}")


if __name__ == "__main__":
    generate_readme()