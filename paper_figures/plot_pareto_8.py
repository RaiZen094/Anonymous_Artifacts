"""Recreate Fig. 7 from the k=8 medians in summary_table.tex."""

from math import log10
from pathlib import Path

from reportlab.pdfgen import canvas


OUT = Path(__file__).with_name("fig_pareto_8.pdf")
W, H = 491.568, 150.892

# name, transmitted bytes, generation seconds, verification seconds, colour
ROWS = [
    ("MPT", 14000, 0.000796, 0.0012, "#3478cf"),
    ("MPT (dedup.)", 9503, 0.000853, 0.0011, "#e97545"),
    ("Verkle (KZG)", 1248, 0.0591, 0.0199, "#1a9c77"),
    ("Groth16", 256, 3.55, 0.0115, "#df9800"),
    ("RISC Zero", 2250600, 2504, 0.264, "#d76598"),
]


def frontier(rows, time_index):
    """Return non-dominated rows, sorted by transmitted size."""
    return [
        row for row in sorted(rows, key=lambda r: r[1])
        if not any(
            other is not row
            and other[1] <= row[1]
            and other[time_index] <= row[time_index]
            and (other[1] < row[1] or other[time_index] < row[time_index])
            for other in rows
        )
    ]


def rgb(hex_colour):
    return tuple(int(hex_colour[i:i + 2], 16) / 255 for i in (1, 3, 5))


c = canvas.Canvas(str(OUT), pagesize=(W, H))


def panel(left, time_index, ylabel, ylo, yhi, yticks):
    bottom, width, height = 34, 181, 103
    xlo, xhi = 2, 7

    def pos(row):
        return (
            left + (log10(row[1]) - xlo) / (xhi - xlo) * width,
            bottom + (log10(row[time_index]) - ylo) / (yhi - ylo) * height,
        )

    c.setLineWidth(0.35)
    c.setStrokeColorRGB(0.78, 0.78, 0.78)
    for exponent in range(xlo, xhi + 1):
        x = left + (exponent - xlo) / (xhi - xlo) * width
        c.line(x, bottom, x, bottom + height)
        c.setFont("Helvetica", 6)
        c.setFillColorRGB(0, 0, 0)
        c.drawCentredString(x, 24, f"10^{exponent}")
    for exponent in yticks:
        y = bottom + (exponent - ylo) / (yhi - ylo) * height
        c.setStrokeColorRGB(0.82, 0.82, 0.82)
        c.line(left, y, left + width, y)
        c.setFillColorRGB(0, 0, 0)
        c.drawRightString(left - 4, y - 2, f"10^{exponent}")
    c.setStrokeColorRGB(0.25, 0.25, 0.25)
    c.rect(left, bottom, width, height, stroke=1, fill=0)
    c.setFont("Helvetica", 7)
    c.drawCentredString(left + width / 2, 10, "Transmitted bytes for 8 accounts")
    c.saveState()
    c.translate(left - 28, bottom + height / 2)
    c.rotate(90)
    c.drawCentredString(0, 0, ylabel)
    c.restoreState()

    points = frontier(ROWS, time_index)
    c.setStrokeColorRGB(0.3, 0.3, 0.3)
    c.setDash(3, 2)
    for a, b in zip(points, points[1:]):
        c.line(*pos(a), *pos(b))
    c.setDash()

    for row in ROWS:
        x, y = pos(row)
        c.setFillColorRGB(*rgb(row[4]))
        c.circle(x, y, 2.7, stroke=0, fill=1)
        c.setFillColorRGB(0.12, 0.12, 0.12)
        c.setFont("Helvetica", 6.3)
        label = "zk-STARK" if row[0] == "RISC Zero" else row[0]
        if row[0] == "MPT (dedup.)":
            c.drawRightString(x - 5, y + 8, label)
        else:
            c.drawString(x + 5, y + (8 if row[0] == "MPT" else 4), label)


panel(44, 3, "Verification time (s)", -3.5, 0.3, [-3, -2, -1, 0])
panel(289, 2, "Generation time (s)", -3.5, 4.1, [-3, -2, -1, 0, 1, 2, 3, 4])
c.showPage()
c.save()
