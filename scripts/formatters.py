from scripts.icons import make_icon

def format_icons(items):
    icons = [make_icon(item) for item in items]

    if not icons:
        return ""

    columns = (len(icons) + 2) // 3
    rows = []

    for index in range(0, len(icons), columns):
        current = icons[index:index + columns]
        rows.append(" &nbsp; ".join(current))

    return (
        '<div align="left">\n'
        + "<br>\n".join(rows)
        + '\n</div>'
    )


def format_list(items):
    return "\n".join(f"- {item}" for item in items)