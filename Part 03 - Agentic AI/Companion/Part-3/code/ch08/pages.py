import base64

import pymupdf


def inspect_page(
    page: pymupdf.Page,
) -> tuple[str, str]:
    text = page.get_text("text", sort=True).strip()
    if page.rect.get_area() * 4 > 8_000_000:
        raise ValueError("crop before rendering")
    image = page.get_pixmap(
        matrix=pymupdf.Matrix(2, 2), alpha=False
    )
    data = base64.b64encode(
        image.tobytes("png")
    ).decode("ascii")
    return text, "data:image/png;base64," + data


if __name__ == "__main__":
    with pymupdf.open() as doc:
        page = doc.new_page(width=200, height=120)
        page.insert_text((15, 60), "TOTAL INR 105.25")
        text, url = inspect_page(page)
        print(text, url.split(",")[0])
