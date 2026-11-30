from html.parser import HTMLParser
from pathlib import Path
from xml.sax.saxutils import escape

from PIL import Image
from reportlab.lib import colors
from reportlab.lib.enums import TA_LEFT
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.utils import ImageReader
from reportlab.pdfgen import canvas
from reportlab.platypus import Paragraph

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "output" / "pdf" / "higher-grain-partner-one-pager.pdf"
OUT.parent.mkdir(parents=True, exist_ok=True)

class SpecParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.in_table = False
        self.cell = None
        self.buffer = []
        self.row = []
        self.rows = []
    def handle_starttag(self, tag, attrs):
        if tag == "table":
            self.in_table = True
        elif self.in_table and tag in ("th", "td"):
            self.cell = tag
            self.buffer = []
    def handle_data(self, data):
        if self.cell:
            self.buffer.append(data)
    def handle_endtag(self, tag):
        if self.in_table and tag in ("th", "td") and self.cell == tag:
            self.row.append(" ".join("".join(self.buffer).split()))
            self.cell = None
        elif self.in_table and tag == "tr":
            if len(self.row) == 2:
                self.rows.append(tuple(self.row))
            self.row = []
        elif tag == "table":
            self.in_table = False

parser = SpecParser()
parser.feed((ROOT / "index.html").read_text())
assert len(parser.rows) == 8, parser.rows

ink = colors.HexColor("#28462e")
cream = colors.HexColor("#fff4e3")
paper = colors.HexColor("#fffaf0")
sage = colors.HexColor("#eaf0cf")
orange = colors.HexColor("#ff9e4e")
line = colors.HexColor("#c9d4b6")

c = canvas.Canvas(str(OUT), pagesize=(612, 792), pageCompression=1)
c.setTitle("Higher Grain — Manufacturing Partner Brief")
c.setAuthor("Higher Grain")

# Header
c.setFillColor(cream)
c.rect(0, 688, 612, 104, fill=1, stroke=0)
logo = Image.open(ROOT / "assets/images/logo-raster.png").convert("RGBA")
c.drawImage(ImageReader(logo), 42, 696, width=72, height=77, mask="auto")
c.setFillColor(ink)
c.setFont("Helvetica-Bold", 19)
c.drawString(132, 750, "Manufacturing partner brief")
c.setFont("Helvetica", 10)
c.drawString(132, 731, "Puffed whole-quinoa cereal  |  New York, NY")
c.setFillColor(orange)
c.roundRect(132, 711, 203, 5, 2.5, fill=1, stroke=0)

# Intro
c.setFillColor(ink)
c.setFont("Helvetica-Bold", 8)
c.drawString(42, 665, "HIGHER GRAIN AT A GLANCE")
intro_style = ParagraphStyle("intro", fontName="Helvetica", fontSize=10, leading=14, textColor=ink, spaceAfter=0)
intro = Paragraph(
    "Seeking a co-manufacturer or ingredient supplier for loose, pressure-puffed whole quinoa. "
    "Open to a paid pilot and co-pack or bulk-shipment options.",
    intro_style,
)
_, intro_h = intro.wrap(528, 100)
intro.drawOn(c, 42, 645 - intro_h)

# Table
table_top = 614
c.setFillColor(ink)
c.roundRect(42, table_top - 30, 528, 30, 10, fill=1, stroke=0)
c.rect(42, table_top - 30, 528, 15, fill=1, stroke=0)
c.setFillColor(paper)
c.setFont("Helvetica-Bold", 8)
c.drawString(56, table_top - 19, "SPECIFICATION")
c.drawString(203, table_top - 19, "TARGET / PREFERENCE")

label_style = ParagraphStyle("label", fontName="Helvetica-Bold", fontSize=9, leading=11.5, textColor=ink)
detail_style = ParagraphStyle("detail", fontName="Helvetica", fontSize=9, leading=11.5, textColor=ink)
y = table_top - 30
for i, (label, detail) in enumerate(parser.rows):
    lp = Paragraph(escape(label), label_style)
    dp = Paragraph(escape(detail), detail_style)
    _, lh = lp.wrap(132, 100)
    _, dh = dp.wrap(352, 100)
    row_h = max(lh, dh) + 15
    if i % 2 == 0:
        c.setFillColor(sage)
        c.rect(42, y - row_h, 528, row_h, fill=1, stroke=0)
    c.setStrokeColor(line)
    c.line(42, y - row_h, 570, y - row_h)
    lp.drawOn(c, 56, y - 7 - lh)
    dp.drawOn(c, 203, y - 7 - dh)
    y -= row_h

if y < 225:
    raise RuntimeError(f"Table too tall for one page: bottom {y:.1f}")

# Bottom information blocks
bottom_top = y - 20
c.setFillColor(ink)
c.setFont("Helvetica-Bold", 8)
c.drawString(42, bottom_top, "PROCESS + TIMING")
c.drawString(333, bottom_top, "CONTACT")
small_style = ParagraphStyle("small", fontName="Helvetica", fontSize=9, leading=12.5, textColor=ink)
process = Paragraph(
    "Gun / pressure puffing. Bench-scale trials since November 2026; pilot trials targeted for Q1 2027. "
    "Planned certifications: USDA Organic and certified gluten-free.",
    small_style,
)
_, ph = process.wrap(260, 100)
process.drawOn(c, 42, bottom_top - 8 - ph)
contact = Paragraph(
    "<b>Ben Manahan</b>, Founder<br/>hello@highergrain.com<br/>highergrain.com  |  New York, NY",
    small_style,
)
_, ch = contact.wrap(235, 100)
contact.drawOn(c, 333, bottom_top - 8 - ch)

# Illustrated product area. Replace with a real close-up once supplied.
c.setFillColor(sage)
c.roundRect(42, 105, 528, 155, 18, fill=1, stroke=0)
c.setFillColor(ink)
c.setFont("Helvetica-Bold", 8)
c.drawString(62, 228, "THE PUFFED GRAIN")
grain_note = Paragraph(
    "Whole quinoa is conditioned, pressure-puffed and dried for crunch. "
    "The illustration at right is brand artwork, not a product photograph.",
    small_style,
)
_, gn_h = grain_note.wrap(305, 100)
grain_note.drawOn(c, 62, 213 - gn_h)
mascot = Image.open(ROOT / "assets/images/mascot-raster.png").convert("RGBA")
c.drawImage(ImageReader(mascot), 414, 110, width=140, height=148, mask="auto")

c.setStrokeColor(line)
c.line(42, 66, 570, 66)
c.setFillColor(ink)
c.setFont("Helvetica", 8)
c.drawString(42, 50, "Higher Grain  |  Puffed quinoa cereal")
c.drawRightString(570, 50, "Partner inquiries: hello@highergrain.com")
c.showPage()
c.save()
print(f"Created {OUT} ({OUT.stat().st_size:,} bytes; table ends at {y:.1f})")
