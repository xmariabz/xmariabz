from scripts.icons import make_icon

def format_icons(items):
    icons = [make_icon(item) for item in items]

    if not icons:
        return ""

    columns = (len(icons) + 2) // 3
    rows = []

    for index in range(0, len(icons), columns):
        current = icons[index:index + columns]

        cells = "".join(
            f'<td align="center">{icon}</td>'
            for icon in current
        )

        rows.append(f"<tr>{cells}</tr>")

    return (
        '<table width="100%">'
        + "".join(rows)
        + '</table>'
    )


def format_list(items):
    return "\n".join(f"- {item}" for item in items)