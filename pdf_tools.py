"""PDF transformations for PDF Tools. All dimensions are PDF points."""
from io import BytesIO
from math import isfinite
from pypdf import PdfReader, PdfWriter, Transformation
from pypdf.generic import RectangleObject

PAPER = {"letter": (612, 792), "a4": (595.2756, 841.8898), "legal": (612, 1008)}
MAX_PAGES = 2500

def read_pdf(data):
    reader = PdfReader(BytesIO(data), strict=False)
    if reader.is_encrypted:
        raise ValueError("encrypted")
    if not 0 < len(reader.pages) <= MAX_PAGES:
        raise ValueError("page_limit")
    return reader

def page_indices(expression, count):
    if not expression.strip():
        return list(range(count))
    out = []
    for token in expression.split(","):
        parts = token.strip().split("-")
        if len(parts) not in (1, 2) or not all(p.strip().isdigit() for p in parts):
            raise ValueError("invalid_range")
        first, last = int(parts[0]), int(parts[-1])
        if not 1 <= first <= last <= count:
            raise ValueError("invalid_range")
        out.extend(range(first - 1, last))
        if len(out) > MAX_PAGES:
            raise ValueError("page_limit")
    return out

def _number(options, key, default=0):
    val = float(options.get(key, default))
    if not isfinite(val) or not 0 <= val <= 100:
        raise ValueError("invalid_margin")
    return val * 72 / 25.4

def _normalized(page):
    if page.rotation:
        page.transfer_rotation_to_content()
    # Additional user units affect physical page sizes. Refuse rather than silently scale incorrectly.
    if float(page.get("/UserUnit", 1)) != 1:
        raise ValueError("user_unit")
    return page

def _box(page):
    b = page.cropbox
    return tuple(float(v) for v in (b.left, b.bottom, b.right, b.top))

def _place(writer, page, box, paper, margin, orientation):
    l, b, r, t = box
    w, h = r-l, t-b
    if min(w, h) <= 0:
        raise ValueError("invalid_crop")
    if paper == "original":
        tw, th = w + margin*2, h + margin*2
    else:
        if paper not in PAPER or orientation not in ("portrait", "landscape", "auto"):
            raise ValueError("invalid_paper")
        tw, th = PAPER[paper]
        if orientation == "landscape" or (orientation == "auto" and w > h):
            tw, th = th, tw
    if min(tw, th) <= 2*margin:
        raise ValueError("invalid_margin")
    scale = min((tw-2*margin)/w, (th-2*margin)/h)
    x, y = (tw-w*scale)/2, (th-h*scale)/2
    dest = writer.add_blank_page(tw, th)
    old = page.cropbox
    # pypdf clips merged content to the crop box. Restore it for subsequent halves.
    old_annots = page.pop("/Annots", None)
    try:
        page.cropbox = RectangleObject(box)
        dest.merge_transformed_page(page, Transformation().translate(-l, -b).scale(scale).translate(x,y))
    finally:
        page.cropbox = old
        if old_annots is not None:
            from pypdf.generic import NameObject
            page[NameObject("/Annots")] = old_annots

def transform(operation, files, options=None):
    options = options or {}
    if not files or (operation != "merge" and len(files) != 1):
        raise ValueError("file_count")
    readers = [read_pdf(f) for f in files]
    writer = PdfWriter()
    if operation == "merge":
        if len(readers) < 2:
            raise ValueError("file_count")
        for reader in readers:
            for page in reader.pages:
                writer.add_page(page)
    elif operation == "extract":
        for index in page_indices(str(options.get("range", "")), len(readers[0].pages)):
            writer.add_page(readers[0].pages[index])
    elif operation in ("resize", "split"):
        paper = options.get("paper", "letter")
        orientation = options.get("orientation", "portrait")
        margin = _number(options, "margin", 5)
        gutter = _number(options, "gutter", 0) if operation == "split" else 0
        layout = options.get("layout", "horizontal")
        if layout not in ("horizontal", "vertical"):
            raise ValueError("invalid_layout")
        reverse = options.get("order") == "reverse"
        for raw in readers[0].pages:
            page = _normalized(raw)
            l,b,r,t = _box(page)
            if operation == "resize":
                boxes = [(l,b,r,t)]
            elif layout == "horizontal":
                middle = (l+r)/2
                boxes = [(l,b,middle-gutter/2,t), (middle+gutter/2,b,r,t)]
            else:
                middle = (b+t)/2
                boxes = [(l,middle+gutter/2,r,t), (l,b,r,middle-gutter/2)]
            if reverse and operation == "split":
                boxes.reverse()
            for box in boxes:
                _place(writer, page, box, paper, margin, orientation)
                if len(writer.pages) > MAX_PAGES:
                    raise ValueError("page_limit")
    else:
        raise ValueError("invalid_operation")
    if len(writer.pages) > MAX_PAGES:
        raise ValueError("page_limit")
    writer.add_metadata({"/Producer": "PDF Tools"})
    output = BytesIO()
    writer.write(output)
    return output.getvalue(), len(writer.pages)
