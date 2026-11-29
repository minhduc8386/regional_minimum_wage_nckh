"""Extract the tables of the converted GSO Labour Force Survey reports into CSV files.

Input : data/raw/nso_lfs_reports/*.md (Markdown converted from the GSO PDF reports)
Output: data/raw/nso_lfs_reports/csv/<report>/<NN>_<bieu_id>.csv  + csv/_index.csv

Layout of every CSV
    page          PDF page the row comes from (to check against the original PDF)
    ma_so         region / province code when present (V1..V6, 01..96), else empty
    chi_tieu      row label (indicator, region, province, age group, ...)
    <values>      numeric columns, normalised to plain numbers (decimal point, no
                  thousands separator). Column names come from a standard template when
                  the table layout is a known GSO layout (quarter x sex, area x sex, ...);
                  otherwise they are named v1..vN and the header text read from the PDF is
                  recorded in csv/_index.csv (column `header_text_pdf`).

Tables that continue over several PDF pages are concatenated. Figures (Hình), the table
of contents, the questionnaire and the concept diagram are skipped.
"""
from __future__ import annotations

import csv
import re
import unicodedata
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SRC_DIR = ROOT / "data" / "raw" / "nso_lfs_reports"
OUT_DIR = SRC_DIR / "csv"

REPORTS = {
    "bao_cao_dieu_tra_lao_dong_viec_lam_2019.md": "lfs_2019",
    "bao_cao_dieu_tra_lao_dong_viec_lam_quy4_2018.md": "lfs_q4_2018",
}
# PDF pages that contain no data tables (cover, table of contents, questionnaire)
SKIP_PAGES = {
    "lfs_2019": set(range(1, 7)) | set(range(198, 233)),
    "lfs_q4_2018": set(range(1, 7)),
}

PAGE_RE = re.compile(r"<!-- Trang PDF (\d+) -->")
BOLD_TITLE_RE = re.compile(r"^\*\*(Biểu\s+([0-9A-Z]+(?:\.\d+)?))(?::\s*(.*?))?\*\*$")
PLAIN_TITLE_RE = re.compile(r"^B\s?iểu\s+(\d+)\s*(\(tiếp theo\))?\s*(.*)$")
APPENDIX_RE = re.compile(r"^\*\*(Phụ lục\s+\d+)\*\*$")
FIGURE_RE = re.compile(r"^\*\*Hình\s+\d")
CODE_RE = re.compile(r"^(V\d|\d{2})$")
CODE_NAME_RE = re.compile(r"^(V\d|\d{2})\s*([^\W\d_].*)$")  # name must start with a letter
NUM_RE = re.compile(r"^-?\d[\d .,]*$")
UNIT_RE = re.compile(r"\s*Đơn vị tính:.*$")

# Cells broken over two lines in the source PDF, re-read manually from the PDF page.
# key: (report, table_id, page, row label) -> full list of values
PATCHES = {
    ("lfs_q4_2018", "Biểu 5", 15, "Cả nước"):
        ["788,9", "743,8", "745,9", "596,9", "1106,5", "1100,0", "1105,8", "1107,9"],
    ("lfs_q4_2018", "Biểu 9", 29, "TOÀN QUỐC"):
        ["53 992,8", "28 222,6", "25 770,2", "54 022,8", "28 317,3", "25 705,4",
         "54 300,9", "28 442,2", "25 858,7", "54 530,3", "28 566,8", "25 963,5"],
    ("lfs_q4_2018", "Biểu 9", 29, "THÀNH THỊ"):
        ["17 217,0", "8 982,8", "8 234,2", "17 223,0", "8 974,0", "8 248,9",
         "17 257,5", "9 021,0", "8 236,5", "18 312,7", "9 553,9", "8 758,8"],
    ("lfs_q4_2018", "Biểu 9", 29, "NÔNG THÔN"):
        ["36 775,8", "19 239,9", "17 536,0", "36 799,8", "19 343,3", "17 456,5",
         "37 043,4", "19 421,2", "17 622,2", "36 217,6", "19 012,9", "17 204,7"],
    ("lfs_q4_2018", "Biểu 12", 34, "THÀNH THỊ|3 Trung cấp chuyên nghiệp"):
        ["6182", "6967", "5574", "6155", "6871", "5581", "6718", "7639", "5979", "6553", "7280", "5939"],
    ("lfs_q4_2018", "Biểu 9", 29, "TOÀN QUỐC|9 Nghề giản đơn"):
        ["19 347,7", "9 488,1", "9 859,6", "19 444,3", "9 432,7", "10 011,6",
         "19 381,0", "9 501,5", "9 879,5", "19 048,4", "9 495,7", "9 552,7"],
    ("lfs_q4_2018", "Biểu 9", 29, "NÔNG THÔN|9 Nghề giản đơn"):
        ["16 581,3", "8 079,1", "8 502,2", "16 692,1", "8 068,1", "8 624,0",
         "16 696,6", "8 149,9", "8 546,7", "16 115,24", "7 967,99", "8 147,26"],
}

SEX = ["chung", "nam", "nu"]


def cross(groups, inner=SEX):
    return [f"{g}_{s}" for g in groups for s in inner]


TEMPLATES = {
    "quarter_sex": cross(["quy1", "quy2", "quy3", "quy4"]),
    "area_sex": cross(["tong_so", "thanh_thi", "nong_thon"]),
    "status_sex": cross(["dan_so_15plus", "lam_viec", "that_nghiep", "khong_hdkt"]),
    "hours": ["tong_so", "1_9_gio", "10_19_gio", "20_29_gio", "30_34_gio",
              "35_39_gio", "40_48_gio", "49_59_gio", "60_gio_tro_len"],
    "sample": ["dia_ban_thang_tong", "dia_ban_thang_thanh_thi", "dia_ban_thang_nong_thon",
               "ho_nam_tong", "ho_nam_thanh_thi", "ho_nam_nong_thon"],
}

T3 = ["tong_so", "nam", "nu"]
PB_TT = ["so_luong_nghin_nguoi", "phan_bo_chung", "phan_bo_nam", "phan_bo_nu",
         "ty_trong_chung", "ty_trong_nam", "ty_trong_nu"]
CMKT = ["tong_so", "day_nghe", "trung_cap", "cao_dang", "dai_hoc_tro_len"]
TT_NT_GIOI = ["chung", "thanh_thi", "nong_thon", "nam", "nu"]
QUY = ["quy1", "quy2", "quy3", "quy4"]
DI_CU = ["so_luong_nghin_nguoi", "di_cu_chung", "di_cu_nam", "di_cu_nu",
         "dan_so_15plus_chung", "dan_so_15plus_nam", "dan_so_15plus_nu"]
NAMED = {
    "lfs_2019": {
        "Biểu 1.1": ["llld_nghin_nguoi", "ty_trong_tong_so", "ty_trong_nam", "ty_trong_nu", "pct_nu"],
        "Biểu 1.2": T3 + ["chenh_lech_nam_nu"],
        "Biểu 1.3": QUY,
        "Biểu 1.4": CMKT,
        "Biểu 1.5": ["llld_thanh_nien_nghin_nguoi", "ty_trong_tong_so", "ty_trong_nam", "ty_trong_nu",
                     "ty_trong_tren_llld_tong", "ty_trong_tren_llld_nam", "ty_trong_tren_llld_nu"],
        "Biểu 1.6": T3 + ["chenh_lech_nam_nu"],
        "Biểu 2.1": ["ty_trong_chung", "ty_trong_nam", "ty_trong_nu", "pct_nu",
                     "ty_so_vl_quy1", "ty_so_vl_quy2", "ty_so_vl_quy3", "ty_so_vl_quy4"],
        "Biểu 2.2": CMKT,
        "Biểu 2.3": T3 + ["pct_nu"],
        "Biểu 2.4": ["so_nguoi_nghin", "ty_trong_tong_so", "ty_trong_nam", "ty_trong_nu", "pct_nu"],
        "Biểu 2.5": ["nong_lam_thuy_san", "cong_nghiep_xay_dung", "dich_vu"],
        "Biểu 2.6": ["2009_tong_so", "2009_pct_nu", "2012_tong_so", "2012_pct_nu", "2019_tong_so", "2019_pct_nu"],
        "Biểu 2.7": PB_TT,
        "Biểu 2.8": ["thanh_nien_chung", "thanh_nien_nam", "thanh_nien_nu",
                     "dan_so_15plus_chung", "dan_so_15plus_nam", "dan_so_15plus_nu"],
        "Biểu 2.9": ["tong_so", "15_24", "25_54", "55_59", "60_tro_len"],
        "Biểu 2.10": T3 + ["pct_nu"],
        "Biểu 3.1": PB_TT,
        "Biểu 3.2": ["so_luong_nghin_nguoi", "ty_trong_trong_tong_co_vl", "phan_bo_chung", "phan_bo_nam",
                     "phan_bo_nu", "ty_trong_nam", "ty_trong_nu"],
        "Biểu 3.3": T3 + ["chenh_lech_gioi_pct"],
        "Biểu 3.4": T3,
        "Biểu 3.5": T3,
        "Biểu 3.6": ["1_9_gio", "10_19_gio", "20_29_gio", "30_34_gio", "35_39_gio",
                     "40_48_gio", "49_59_gio", "60_gio_tro_len"],
        "Biểu 3.7": ["tong_so", "thanh_thi", "nong_thon", "chenh_lech_tt_nt"],
        "Biểu 3.8": ["co_hop_dong", "thoa_thuan_mieng", "khong_hop_dong"],
        "Biểu 4.1": ["so_nguoi_nghin", "ty_trong_tong_so", "ty_trong_nam", "ty_trong_nu", "pct_nu"],
        "Biểu 4.2": ["chung", "nam", "nu", "pct_nu"],
        "Biểu 4.3": ["so_nguoi_nghin", "tong_so", "nam", "nu", "thanh_thi", "nong_thon", "pct_nu"],
        "Biểu 4.4": TT_NT_GIOI,
        "Biểu 4.5": TT_NT_GIOI,
        "Biểu 4.6": PB_TT,
        "Biểu 4.7": ["thanh_nien_tong", "thanh_nien_nam", "thanh_nien_nu",
                     "25plus_tong", "25plus_nam", "25plus_nu"],
        "Biểu 4.8": ["tong_so", "nop_don", "dich_vu_viec_lam", "ban_be_nguoi_than", "dat_quang_cao",
                     "thong_bao_tuyen_dung", "da_phong_van", "tim_tu_do", "chuan_bi_sxkd", "khac"],
        "Biểu 4.9": TT_NT_GIOI,
        "Biểu 5.1": TT_NT_GIOI + ["pct_nu"],
        "Biểu 5.2": PB_TT,
        "Biểu 5.3": T3 + ["pct_nu"],
        "Biểu 5.4": PB_TT,
        "Biểu 6.1": ["so_luong_nghin_nguoi", "ty_trong_tong_so", "ty_trong_nam", "ty_trong_nu",
                     "ty_trong_tren_dan_so_tong", "ty_trong_tren_dan_so_nam", "ty_trong_tren_dan_so_nu"],
        "Biểu 6.2": DI_CU, "Biểu 6.3": DI_CU, "Biểu 6.4": DI_CU,
    },
    "lfs_q4_2018": {
        "Biểu 1": ["ty_trong_chung", "ty_trong_nam", "ty_trong_nu", "pct_nu",
                   "ty_le_tham_gia_chung", "ty_le_tham_gia_nam", "ty_le_tham_gia_nu"],
        "Biểu 2": ["ty_trong_chung", "ty_trong_nam", "ty_trong_nu", "pct_nu",
                   "ty_so_vl_chung", "ty_so_vl_nam", "ty_so_vl_nu"],
        "Biểu 3": ["nong_lam_thuy_san", "cong_nghiep_xay_dung", "dich_vu",
                   "nha_nuoc", "ngoai_nha_nuoc", "von_nuoc_ngoai"],
        "Biểu 4": ["toan_quoc", "thanh_thi", "nong_thon", "nam", "nu"],
        "Biểu 5": [f"thieu_vl_{q}" for q in QUY] + [f"that_nghiep_{q}" for q in QUY],
        "Biểu 7": QUY,
        "Biểu 8": [f"thanh_nien_{q}" for q in QUY] + [f"25plus_{q}" for q in QUY],
        "Biểu 9": ["toan_quoc", "nam", "nu", "thanh_thi", "nong_thon"],
        "Biểu 10": ["dan_so_15plus", "luc_luong_lao_dong", "ngoai_llld"],
    },
}


def is_number(cell: str) -> bool:
    s = cell.strip()
    if not s or not NUM_RE.match(s):
        return False
    if len(s.split()) > 2:  # several numbers merged into one cell by the PDF layout
        return False
    return True


def expand_merged(vals: list[str]) -> list[str]:
    """Split cells where the PDF merged several 'ddd ddd' numbers (e.g. '229 595 100 369')."""
    out = []
    for v in vals:
        v = re.sub(r"(\d), (\d)", r"\1,\2", v)  # '7 661, 3' typo in the PDF
        g = v.split()
        # two complete decimals merged, e.g. '100.0 100.0' or '6,127.3 12,527.1'
        if len(g) == 2 and all(re.fullmatch(r"[\d,.]*[.,]\d{1,2}", x) for x in g):
            out += g
            continue
        if len(g) > 2 and len(g) % 2 == 0 and all(x.isdigit() for x in g) and all(len(x) == 3 for x in g[1::2]):
            out += [" ".join(g[j:j + 2]) for j in range(0, len(g), 2)]
        else:
            out.append(v)
    return out


def to_number(cell: str) -> str:
    s = cell.strip()
    if not is_number(s):
        return s
    t = s.replace(" ", "")
    if "," in t and "." in t:  # both used: the last separator is the decimal mark
        if t.rfind(",") > t.rfind("."):  # 54.530,3
            t = t.replace(".", "").replace(",", ".")
        else:  # 55,475.7 (some 2019 annex tables)
            t = t.replace(",", "")
    elif "," in t:  # comma = decimal mark (no 'd,ddd' thousands occur in these reports)
        t = t.replace(",", ".")
    elif re.fullmatch(r"-?\d{1,3}(\.\d{3})+", t):  # 1.107 = thousands
        t = t.replace(".", "")
    try:
        float(t)
    except ValueError:
        return s
    return t


def slug(text: str) -> str:
    text = unicodedata.normalize("NFKD", text.replace("đ", "d").replace("Đ", "D"))
    text = "".join(c for c in text if not unicodedata.combining(c))
    return re.sub(r"[^A-Za-z0-9]+", "_", text).strip("_").lower()


def parse_row(line: str) -> list[str]:
    cells = re.split(r"(?<!\\)\|", line.strip()[1:-1])
    return [c.strip().replace("\\|", "|") for c in cells]


def split_label(cells: list[str]):
    """Return (code, label, value_cells)."""
    cells = list(cells)
    while cells and not cells[0]:
        cells.pop(0)
    if not cells:
        return "", "", []
    if CODE_RE.match(cells[0]):  # drop empty cells between a code and its name
        while len(cells) > 1 and not cells[1]:
            cells.pop(1)
    code, label = "", cells[0]
    rest = cells[1:]
    if CODE_RE.match(cells[0]) and len(cells) > 1 and cells[1] and not is_number(cells[1]):
        code, label, rest = cells[0], cells[1], cells[2:]
    else:
        m = CODE_NAME_RE.match(cells[0])
        if m:
            code, label = m.group(1), m.group(2)
    # leading text cells that are not numbers belong to the label (wrapped labels)
    while rest and rest[0] and not is_number(rest[0]):
        label += " " + rest.pop(0)
    return code, label.strip(), rest


def clean_rows(rows):
    """Repair PDF layout glitches in a table block."""
    out = []
    for code, label, vals in rows:
        has_num = any(is_number(v) for v in vals)
        # a lone list number ('8') or header fragment with no data -> drop
        if re.fullmatch(r"\d{1,2}", label) and not has_num:
            continue
        if any("Quý" in v for v in vals):  # repeated column-header fragment
            continue
        # values printed on the line after their label: label cell is actually a number
        if is_number(label) and not re.fullmatch(r"(19|20)\d\d", label) and out and                 not any(is_number(v) for v in out[-1][2]):
            pc, pl, _ = out[-1]
            out[-1] = (pc, pl, [v for v in [label] + vals if v])
            continue
        # single-digit list numbers ('3', 'Trung cấp ...') belong to the label
        if re.fullmatch(r"\d", label) and vals and vals[0] and not is_number(vals[0]):
            label, vals = f"{label} {vals[0]}", vals[1:]
        if label or any(vals):
            out.append((code, label, vals))
    return merge_wrapped(out)


def merge_wrapped(rows):
    """Join rows whose label wrapped onto two lines in the PDF.

    Typical shape (k = 12 values):  'Trung du và miền núi phía' (no values)
                                    'V1'  + first 9 values
                                    'Bắc' + last 3 values
    """
    def nums(vals):
        return [v for v in expand_merged(vals) if is_number(v)]
    k = max((len(nums(v)) for _, _, v in rows), default=0)
    out, i = [], 0
    while i < len(rows):
        code, label, vals = rows[i]
        a = nums(vals)
        if 0 < len(a) < k and i + 1 < len(rows):
            ncode, nlabel, nvals = rows[i + 1]
            b = nums(nvals)
            prefix = ""
            if len(a) + len(b) == k + 1 and re.fullmatch(r"\d", a[0]):  # list number among values
                prefix, a = a[0] + " ", a[1:]
            if b and len(a) + len(b) == k and not ncode and not is_number(nlabel or "x"):
                head = label
                if (CODE_RE.match(label) or re.fullmatch(r"\d", label)) and out and not nums(out[-1][2]):
                    _, plabel, _ = out.pop()
                    if CODE_RE.match(label):
                        code, head = label, plabel
                    else:
                        head = f"{label} {plabel}"
                out.append((code, f"{prefix}{head} {nlabel}".strip(), a + b))
                i += 2
                continue
        out.append((code, label, vals))
        i += 1
    return out


def extract(md_path: Path, tag: str):
    lines = md_path.read_text(encoding="utf-8").split("\n")
    tables = []
    page, cur_id, cur_title, need_title, in_figure = 0, None, None, False, False
    last_text = ""
    i = 0
    while i < len(lines):
        line = lines[i].strip()
        m = PAGE_RE.search(line)
        if m:
            page = int(m.group(1))
            i += 1
            continue
        if line.startswith("## "):
            cur_id, cur_title, in_figure = None, None, False
        if FIGURE_RE.match(line) and ":" in line:
            in_figure = True
        mb, mp, ma = BOLD_TITLE_RE.match(line), PLAIN_TITLE_RE.match(line), APPENDIX_RE.match(line)
        if mb or ma:
            in_figure = False
            if mb:
                new_id = mb.group(1)
                cur_title = new_id + (f": {mb.group(3)}" if mb.group(3) else "")
                need_title = not mb.group(3)
            else:
                new_id, cur_title, need_title = ma.group(1), ma.group(1), True
            cur_id = new_id
            i += 1
            continue
        if mp:
            in_figure = False
            new_id = f"Biểu {mp.group(1)}"
            if new_id != cur_id:
                cur_id, cur_title = new_id, f"{new_id}: {UNIT_RE.sub('', mp.group(3)).strip()}"
            i += 1
            continue
        if line and not line.startswith(("|", "<!--", "#")):
            if need_title:
                cur_title += ": " + UNIT_RE.sub("", line).strip()
                need_title = False
            last_text = line
        if line.startswith("|"):
            block = []
            while i < len(lines) and lines[i].startswith("|"):
                block.append(lines[i])
                i += 1
            if page in SKIP_PAGES[tag] or in_figure:
                continue
            header = parse_row(block[0])
            body = [parse_row(b) for b in block[2:]]
            if any(header) and any(is_number(c) for c in header[1:]):
                body = [header] + body  # header line was actually a data row
                header = []
            rows = clean_rows([split_label(r) for r in body])
            ntab = Counter(sum(is_number(c) for c in r[2]) for r in rows if r[2])
            if not rows or not ntab or max(ntab) == 0:
                continue
            tid = cur_id or f"Bảng trang {page}"
            if tag == "lfs_q4_2018" and page in (7, 8):
                tid = cur_id = "Chỉ tiêu chủ yếu"
                cur_title = "Một số chỉ tiêu chủ yếu của thị trường lao động, theo quý năm 2018"
            title = cur_title or (last_text[:150] if last_text else f"Bảng trang {page}")
            if tables and tables[-1]["id"] == tid and tid == cur_id:
                tables[-1]["rows"] += [(page, *r) for r in rows]
                tables[-1]["pages"].add(page)
            else:
                tables.append({"id": tid, "title": title, "header_text": " | ".join(h for h in header if h),
                               "rows": [(page, *r) for r in rows], "pages": {page}})
            continue
        i += 1
    return tables


def choose_columns(tag: str, table: dict, k: int) -> list[str]:
    title = table["title"].upper()
    page = min(table["pages"])
    tid = table["id"]
    part2 = (tag == "lfs_2019" and page >= 56) or (tag == "lfs_q4_2018" and page >= 21)
    if tid.startswith("Phụ lục") and k == 6:
        return TEMPLATES["sample"]
    if part2 and k == 12:
        if tag == "lfs_2019" and tid in ("Biểu 1", "Biểu 2"):
            return TEMPLATES["status_sex"]
        return TEMPLATES["quarter_sex"]
    if part2 and k == 9:
        if "NHÓM GIỜ" in title:
            return TEMPLATES["hours"]
        return TEMPLATES["area_sex"]
    if tag == "lfs_q4_2018" and page in (7, 8) and k == 4:
        return ["quy1_2018", "quy2_2018", "quy3_2018", "quy4_2018"]
    if tag == "lfs_2019" and tid in ("Biểu A",) and k == 4:
        return ["nam_2016", "nam_2017", "nam_2018", "nam_2019"]
    if tag == "lfs_2019" and tid in ("Biểu B",) and k == 4:
        return ["quy1", "quy2", "quy3", "quy4"]
    named = NAMED.get(tag, {}).get(tid)
    if named and not part2 and len(named) == k:
        return named
    return [f"v{j + 1}" for j in range(k)]


def main():
    index_rows = []
    for fname, tag in REPORTS.items():
        out = OUT_DIR / tag
        out.mkdir(parents=True, exist_ok=True)
        for old in out.glob("*.csv"):
            old.unlink()
        seen: Counter = Counter()
        n = 0
        for t in extract(SRC_DIR / fname, tag):
            # number of value columns = most numeric cells found in any row
            k = max(sum(is_number(c) for c in r[3]) for r in t["rows"])
            cols = choose_columns(tag, t, k)
            n += 1
            base = slug(t["id"])
            seen[base] += 1
            suffix = f"_p{min(t['pages'])}" if seen[base] > 1 else ""
            fpath = out / f"{n:02d}_{base}{suffix}.csv"
            with fpath.open("w", encoding="utf-8-sig", newline="") as f:
                w = csv.writer(f)
                w.writerow(["page", "ma_so", "chi_tieu"] + cols)
                group = ""
                n_incomplete = 0
                province_table = any(r[1] and r[1] != "10" for r in t["rows"])
                for pg, code, label, vals in t["rows"]:
                    vals = expand_merged(vals)
                    if label in ("TOÀN QUỐC", "THÀNH THỊ", "NÔNG THÔN"):
                        group = label
                    if re.fullmatch(r"\d{1,3}[.,]\d", label) or                             (is_number(label) and not re.fullmatch(r"(19|20)\d\d", label)):
                        continue  # fragment of a number split over two lines in the PDF
                    if code == "10" and not province_table:  # list item '10', not Lào Cai
                        code, label = "", f"10 {label}"
                    if re.fullmatch(r"\d", label) and any(v and not is_number(v) for v in vals):
                        txt = next(v for v in vals if v and not is_number(v))
                        label, vals = f"{label} {txt}", [v for v in vals if v != txt]
                    if label == "1 thủy sản":  # first label line sits outside the table in the PDF
                        label = "1 Nông, lâm nghiệp và thủy sản"
                    if re.fullmatch(r"9", label) and vals and vals[0] == "" and "Nghề giản đơn" in vals:
                        label = "9 Nghề giản đơn"
                    patch = PATCHES.get((tag, t["id"], pg, label)) or                         PATCHES.get((tag, t["id"], pg, f"{group}|{label}"))
                    if patch:
                        vals = patch
                    else:
                        vals = [v for v in vals if v] if sum(bool(v) for v in vals) == k else vals
                    nnum = sum(is_number(v) for v in vals)
                    if 0 < nnum < k and not label.startswith(("Trong đó", "Các ")):
                        n_incomplete += 1
                    vals = vals[-k:] if len(vals) > k else [""] * (k - len(vals)) + vals
                    w.writerow([pg, code, label] + [to_number(v) for v in vals])
            index_rows.append([tag, fpath.relative_to(OUT_DIR).as_posix(), t["id"], t["title"],
                               min(t["pages"]), max(t["pages"]), len(t["rows"]), k,
                               "generic_v1_vN" if cols[0] == "v1" else "named", n_incomplete,
                               t["header_text"]])
    with (OUT_DIR / "_index.csv").open("w", encoding="utf-8-sig", newline="") as f:
        w = csv.writer(f)
        w.writerow(["report", "file", "table_id", "title", "page_from", "page_to",
                    "n_rows", "n_value_cols", "column_names", "rows_with_missing_values", "header_text_pdf"])
        w.writerows(index_rows)
    print(f"Wrote {len(index_rows)} tables to {OUT_DIR}")


if __name__ == "__main__":
    main()
