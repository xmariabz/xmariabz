from scripts.icons import make_icon


def format_icons(items):
    return " ".join(make_icon(item) for item in items)


def format_list(items):
    return "\n".join(f"- {item}" for item in items)
