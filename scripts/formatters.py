from scripts.icons import make_icon


def format_icons(items):
    icons = " ".join(make_icon(item) for item in items)
    return f'<p align="left">{icons}</p>'


def format_list(items):
    return "\n".join(f"- {item}" for item in items)