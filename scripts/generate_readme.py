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

    all_technologies = (
        technologies["languages"]
        + technologies["frontend"]
        + technologies["backend"]
        + technologies["api"]
        + technologies["database"]
        + technologies["tools"]
        + technologies["ai"]
    )

    data = {
        "about": format_list(profile["about"]),
        "technology_icons": format_icons(all_technologies),
    }

    readme = Template(template_content).substitute(data)

    OUTPUT_FILE.write_text(readme, encoding="utf-8")

    print("README generated successfully!")
    print(f"Location: {OUTPUT_FILE}")


if __name__ == "__main__":
    generate_readme()