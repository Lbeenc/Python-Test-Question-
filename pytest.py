from urllib.request import urlopen
from lxml import html

def decode_message(url):
    with urlopen(url, timeout=30) as response:
        doc = html.fromstring(response.read().decode("utf-8"))

    rows = {}
    width = 0

    # Read the coordinates and characters, skipping the header
    for row in doc.xpath("//table//tr")[1:]:
        cells = row.xpath("./td")
        x = int(cells[0].text_content())
        char = cells[1].text_content()
        y = int(cells[2].text_content())

        rows.setdefault(y, {})[x] = char
        width = max(width, x + 1)

    # Print the grid from top to bottom
    for y in range(max(rows, default=-1), -1, -1):
        line = [" "] * width

        for x, char in rows.get(y, {}).items():
            line[x] = char

        print("".join(line))
