"""Tải ảnh Wikimedia và sinh hình SVG cho bài 8 (DIKW và CRISP-DM)."""
from __future__ import annotations

import json
import ssl
import time
import urllib.parse
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
IMG = ROOT / "img" / "bai08"
IMG.mkdir(parents=True, exist_ok=True)
UA = "gtkhdl-lecture-slides/1.0 (university lecture slides; non-commercial)"
API = "https://commons.wikimedia.org/w/api.php"
SSL_CTX = ssl._create_unverified_context()

ITEMS = {
    "john-snow": (["John Snow.jpg", "John Snow portrait.jpg"], "John Snow physician portrait", 500),
    "snow-map": (["Snow-cholera-map-1.jpg"], "Snow cholera map 1854", 1100),
    "broad-street-pump": (["John Snow memorial and public house.jpg", "Broadwick Street Pump.jpg"], "Broad Street pump John Snow", 800),
    "chest-xray": (["Normal posteroanterior(PA) chest radiograph (X-ray).jpg"], "normal chest radiograph PA", 700),
    "smartphone": (["Person using a smartphone.jpg", "Woman using smartphone.jpg", "Using a smartphone.jpg"], "person using smartphone", 800),
    "traffic-camera": (["Traffic camera.jpg", "Speed camera.jpg", "Traffic enforcement camera.jpg"], "traffic camera street", 800),
    "gps": (["Garmin GPS.jpg", "GPS navigation device.jpg", "Car GPS navigation.jpg"], "GPS navigation device", 700),
    "anscombe": (["Anscombe's quartet 3.svg", "Anscombe.svg"], "Anscombe quartet", 1000),
    "crisp-dm": (["CRISP-DM Process Diagram.png", "CRISP-DM Process Diagram.jpg"], "CRISP-DM process diagram", 900),
    "dikw": (["DIKW Pyramid.svg", "DIKW (1).svg", "DIKW.png"], "DIKW pyramid", 800),
    "berkeley": (["Sather Tower and Sather Gate.jpg", "UC Berkeley campus.jpg"], "UC Berkeley Sather Tower", 800),
    "nightingale-ward": (["Florence Nightingale.jpg"], "Florence Nightingale", 500),
}


def get(url: str) -> bytes:
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    for attempt in range(6):
        try:
            with urllib.request.urlopen(req, timeout=90, context=SSL_CTX) as r:
                return r.read()
        except Exception as e:
            wait = 3 * (attempt + 1)
            print(f"   ... {e}; chờ {wait}s")
            time.sleep(wait)
    raise RuntimeError("tải thất bại: " + url)


def api(params: dict) -> dict:
    q = urllib.parse.urlencode(params)
    raw = get(API + "?" + q)
    return json.loads(raw.decode("utf-8"))


def info_for(title: str, width: int):
    j = api({
        "action": "query", "titles": "File:" + title, "prop": "imageinfo",
        "iiprop": "url|extmetadata|size|mime", "iiurlwidth": str(width),
        "format": "json", "redirects": "1",
    })
    page = next(iter(j["query"]["pages"].values()))
    if "imageinfo" not in page:
        return None
    return page["title"], page["imageinfo"][0]


def search(q: str):
    j = api({"action": "query", "list": "search", "srsearch": q, "srnamespace": "6", "srlimit": "6", "format": "json"})
    hits = j.get("query", {}).get("search", [])
    return [h["title"].removeprefix("File:") for h in hits]


def strip(s: str) -> str:
    import html, re
    return html.unescape(re.sub(r"<[^>]+>", "", s or "")).strip()


def download_images():
    credits_path = ROOT / "tools" / "image_credits.json"
    credits = json.loads(credits_path.read_text("utf-8")) if credits_path.exists() else {}
    for key, (cands, query, width) in ITEMS.items():
        existing = list(IMG.glob(key + ".*"))
        if existing and key in credits:
            print(f"[{key}] đã có")
            continue
        got = None
        for t in cands:
            try:
                got = info_for(t, width)
            except Exception as e:
                print(f"[{key}] lỗi khi hỏi {t}: {e}")
                got = None
            if got:
                break
            time.sleep(0.4)
        if not got:
            try:
                hints = search(query)
            except Exception as e:
                hints = []
                print(f"[{key}] tìm kiếm lỗi: {e}")
            print(f"[{key}] không thấy {cands}; gợi ý: {hints}")
            for t in hints:
                try:
                    got = info_for(t, width)
                except Exception:
                    got = None
                if got:
                    break
                time.sleep(0.4)
        if not got:
            print(f"[{key}] BỎ QUA")
            continue
        title, ii = got
        meta = ii.get("extmetadata", {})
        mime = ii["mime"]
        keep_original = mime in ("image/svg+xml", "image/gif") or ii["width"] <= width
        url = ii["url"] if keep_original else ii.get("thumburl") or ii["url"]
        ext = Path(urllib.parse.urlparse(url).path).suffix.lower() or ".jpg"
        out = IMG / f"{key}{ext}"
        if not out.exists():
            out.write_bytes(get(url))
            time.sleep(1.2)
        credits[key] = {
            "file": out.name,
            "folder": "bai08",
            "commons_title": title,
            "page": ii["descriptionurl"],
            "artist": strip(meta.get("Artist", {}).get("value")),
            "license": strip(meta.get("LicenseShortName", {}).get("value")),
            "date": strip(meta.get("DateTimeOriginal", {}).get("value")),
            "description": strip(meta.get("ImageDescription", {}).get("value"))[:220],
            "bytes": out.stat().st_size,
        }
        credits_path.write_text(json.dumps(credits, ensure_ascii=False, indent=1), "utf-8")
        print(f"[{key}] OK {title} | {credits[key]['license']} | {out.stat().st_size // 1024} KB")


BLUE, ORANGE, GREEN, RED, PURPLE, GREY = "#2A7291", "#E8890C", "#2E8B57", "#E62727", "#6D4AA8", "#8A8A8A"


def write(name: str, svg: str):
    path = IMG / name
    path.write_text(svg, encoding="utf-8")
    print("SVG", path.name)


def svg_dikw():
    write("dikw-pyramid.svg", f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 920 520" role="img" aria-label="Tháp DIKW">
  <rect width="920" height="520" fill="#ffffff"/>
  <polygon points="460,28 620,148 300,148" fill="#FDF3E3" stroke="{ORANGE}" stroke-width="3"/>
  <polygon points="300,148 620,148 700,268 220,268" fill="#EAF5EF" stroke="{GREEN}" stroke-width="3"/>
  <polygon points="220,268 700,268 780,388 140,388" fill="#E4F2F5" stroke="{BLUE}" stroke-width="3"/>
  <polygon points="140,388 780,388 860,508 60,508" fill="#F3F2EC" stroke="#8A8A8A" stroke-width="3"/>
  <text x="460" y="108" text-anchor="middle" font-family="Segoe UI, Arial" font-size="28" font-weight="700" fill="#8A5A08">WISDOM</text>
  <text x="460" y="132" text-anchor="middle" font-family="Segoe UI, Arial" font-size="16" fill="#553582">Trí tuệ · nên làm gì?</text>
  <text x="460" y="214" text-anchor="middle" font-family="Segoe UI, Arial" font-size="28" font-weight="700" fill="#1E6B40">KNOWLEDGE</text>
  <text x="460" y="240" text-anchor="middle" font-family="Segoe UI, Arial" font-size="16" fill="#1E6B40">Tri thức · vì sao?</text>
  <text x="460" y="334" text-anchor="middle" font-family="Segoe UI, Arial" font-size="28" font-weight="700" fill="#1F5F73">INFORMATION</text>
  <text x="460" y="360" text-anchor="middle" font-family="Segoe UI, Arial" font-size="16" fill="#1F5F73">Thông tin · điều gì đang xảy ra?</text>
  <text x="460" y="454" text-anchor="middle" font-family="Segoe UI, Arial" font-size="28" font-weight="700" fill="#333">DATA</text>
  <text x="460" y="480" text-anchor="middle" font-family="Segoe UI, Arial" font-size="16" fill="#333">Dữ liệu · quan sát được gì?</text>
</svg>''')


def svg_crisp():
    write("crisp-dm.svg", f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 980 560" role="img" aria-label="Sáu giai đoạn CRISP-DM">
  <rect width="980" height="560" fill="#ffffff"/>
  <circle cx="490" cy="280" r="78" fill="#F3F2EC" stroke="{PURPLE}" stroke-width="3"/>
  <text x="490" y="272" text-anchor="middle" font-family="Segoe UI, Arial" font-size="18" font-weight="700" fill="{PURPLE}">CRISP-DM</text>
  <text x="490" y="298" text-anchor="middle" font-family="Segoe UI, Arial" font-size="13" fill="#553582">vòng lặp, không phải</text>
  <text x="490" y="316" text-anchor="middle" font-family="Segoe UI, Arial" font-size="13" fill="#553582">đường thẳng một chiều</text>
  <g font-family="Segoe UI, Arial">
    <rect x="360" y="28" width="260" height="78" rx="12" fill="#E4F2F5" stroke="{BLUE}" stroke-width="2.5"/>
    <text x="490" y="60" text-anchor="middle" font-size="18" font-weight="700" fill="{BLUE}">1. Business Understanding</text>
    <text x="490" y="84" text-anchor="middle" font-size="14" fill="#1F5F73">Hiểu bài toán và tiêu chí thành công</text>

    <rect x="700" y="128" width="250" height="78" rx="12" fill="#E4F2F5" stroke="{BLUE}" stroke-width="2.5"/>
    <text x="825" y="160" text-anchor="middle" font-size="18" font-weight="700" fill="{BLUE}">2. Data Understanding</text>
    <text x="825" y="184" text-anchor="middle" font-size="14" fill="#1F5F73">Nguồn, chất lượng, quyền dùng</text>

    <rect x="700" y="354" width="250" height="78" rx="12" fill="#FDF3E3" stroke="{ORANGE}" stroke-width="2.5"/>
    <text x="825" y="386" text-anchor="middle" font-size="18" font-weight="700" fill="#8A5A08">3. Data Preparation</text>
    <text x="825" y="410" text-anchor="middle" font-size="14" fill="#8A5A08">Làm sạch, tích hợp, tạo đặc trưng</text>

    <rect x="360" y="454" width="260" height="78" rx="12" fill="#EAF5EF" stroke="{GREEN}" stroke-width="2.5"/>
    <text x="490" y="486" text-anchor="middle" font-size="18" font-weight="700" fill="#1E6B40">4. Modeling</text>
    <text x="490" y="510" text-anchor="middle" font-size="14" fill="#1E6B40">Chọn phương pháp theo bài toán</text>

    <rect x="30" y="354" width="250" height="78" rx="12" fill="#EAF5EF" stroke="{GREEN}" stroke-width="2.5"/>
    <text x="155" y="386" text-anchor="middle" font-size="18" font-weight="700" fill="#1E6B40">5. Evaluation</text>
    <text x="155" y="410" text-anchor="middle" font-size="14" fill="#1E6B40">Metric khớp chi phí sai lầm</text>

    <rect x="30" y="128" width="250" height="78" rx="12" fill="#F1EAFA" stroke="{PURPLE}" stroke-width="2.5"/>
    <text x="155" y="160" text-anchor="middle" font-size="18" font-weight="700" fill="{PURPLE}">6. Deployment</text>
    <text x="155" y="184" text-anchor="middle" font-size="14" fill="#553582">Đưa kết quả tới người dùng</text>
  </g>
  <path d="M490 106 C620 106 760 128 760 128" fill="none" stroke="{BLUE}" stroke-width="2.5" marker-end="url(#arr)"/>
  <path d="M825 206 C825 280 825 354 825 354" fill="none" stroke="{ORANGE}" stroke-width="2.5"/>
  <path d="M700 393 C620 454 560 454 560 454" fill="none" stroke="{GREEN}" stroke-width="2.5"/>
  <path d="M360 493 C250 493 155 432 155 432" fill="none" stroke="{GREEN}" stroke-width="2.5"/>
  <path d="M155 354 C155 250 155 206 155 206" fill="none" stroke="{PURPLE}" stroke-width="2.5"/>
  <path d="M280 167 C360 106 430 106 430 106" fill="none" stroke="{PURPLE}" stroke-width="2.5"/>
  <path d="M200 393 C280 250 360 210 410 230" fill="none" stroke="{RED}" stroke-width="2" stroke-dasharray="7 6"/>
  <text x="300" y="300" font-family="Segoe UI, Arial" font-size="13" fill="{RED}">quay lại khi dữ liệu hoặc bài toán đổi</text>
</svg>''')


def svg_two_means():
    def dots(vals, y, color):
        seen = {}
        parts = []
        for v in vals:
            k = seen.get(v, 0)
            seen[v] = k + 1
            x = 80 + v * 52
            yy = y + (k - (vals.count(v) - 1) / 2) * 16
            parts.append(f'<circle cx="{x:.1f}" cy="{yy:.1f}" r="9" fill="{color}"/>')
        return "".join(parts)
    a = [7, 7, 7, 7, 7, 7, 7]
    b = [2, 3, 5, 7, 9, 11, 12]
    write("two-class-means.svg", f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 860 360" role="img" aria-label="Hai lớp cùng điểm trung bình 7">
  <rect width="860" height="360" fill="#ffffff"/>
  <text x="20" y="32" font-family="Segoe UI, Arial" font-size="20" font-weight="700" fill="#222">Hai lớp cùng trung bình 7, phân bố khác nhau</text>
  <line x1="70" y1="270" x2="800" y2="270" stroke="#444" stroke-width="2"/>
  {''.join(f'<text x="{80+i*52}" y="296" text-anchor="middle" font-family="Segoe UI, Arial" font-size="14" fill="#444">{i}</text>' for i in range(0,13))}
  <text x="430" y="332" text-anchor="middle" font-family="Segoe UI, Arial" font-size="15" fill="#444">Điểm</text>
  <text x="24" y="128" font-family="Segoe UI, Arial" font-size="16" font-weight="700" fill="{BLUE}">Lớp A</text>
  {dots(a, 128, BLUE)}
  <text x="24" y="214" font-family="Segoe UI, Arial" font-size="16" font-weight="700" fill="{ORANGE}">Lớp B</text>
  {dots(b, 206, ORANGE)}
  <line x1="{80+7*52}" y1="58" x2="{80+7*52}" y2="270" stroke="{RED}" stroke-dasharray="6 5" stroke-width="2"/>
  <text x="520" y="78" font-family="Segoe UI, Arial" font-size="14" fill="{RED}">trung bình = 7</text>
</svg>''')


def svg_hist():
    # pedagogical histogram, mean around 6.8, left tail and a high cluster
    bins = [2, 4, 7, 11, 16, 22, 28, 24, 18, 12, 7, 4]
    labels = ["0", "1", "2", "3", "4", "5", "6", "7", "8", "9", "10"]
    maxb = max(bins)
    bars = []
    for i, v in enumerate(bins):
        h = 180 * v / maxb
        x = 70 + i * 58
        y = 250 - h
        bars.append(f'<rect x="{x}" y="{y:.1f}" width="46" height="{h:.1f}" fill="{BLUE}"/>')
        bars.append(f'<text x="{x+23}" y="272" text-anchor="middle" font-family="Segoe UI, Arial" font-size="13" fill="#444">{i}</text>')
    write("score-histogram.svg", f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 820 320" role="img" aria-label="Histogram điểm thi giả định">
  <rect width="820" height="320" fill="#ffffff"/>
  <text x="20" y="32" font-family="Segoe UI, Arial" font-size="20" font-weight="700" fill="#222">Histogram điểm: trung bình 6,8 chưa kể hết câu chuyện</text>
  <line x1="60" y1="250" x2="780" y2="250" stroke="#444" stroke-width="2"/>
  <line x1="60" y1="50" x2="60" y2="250" stroke="#444" stroke-width="2"/>
  {''.join(bars)}
  <line x1="{70+6.8*58}" y1="50" x2="{70+6.8*58}" y2="250" stroke="{ORANGE}" stroke-width="2.5" stroke-dasharray="6 5"/>
  <text x="{78+6.8*58}" y="68" font-family="Segoe UI, Arial" font-size="14" fill="{ORANGE}">trung bình 6,8</text>
  <text x="400" y="304" text-anchor="middle" font-family="Segoe UI, Arial" font-size="14" fill="#444">Điểm (ví dụ giảng dạy, không phải một lớp thật)</text>
</svg>''')


def svg_anscombe():
    # Classic Anscombe numbers
    sets = {
        "I":  [(10, 8.04), (8, 6.95), (13, 7.58), (9, 8.81), (11, 8.33), (14, 9.96), (6, 7.24), (4, 4.26), (12, 10.84), (7, 4.82), (5, 5.68)],
        "II": [(10, 9.14), (8, 8.14), (13, 8.74), (9, 8.77), (11, 9.26), (14, 8.10), (6, 6.13), (4, 3.10), (12, 9.13), (7, 7.26), (5, 4.74)],
        "III":[(10, 7.46), (8, 6.77), (13, 12.74), (9, 7.11), (11, 7.81), (14, 8.84), (6, 6.08), (4, 5.39), (12, 8.15), (7, 6.42), (5, 5.73)],
        "IV": [(8, 6.58), (8, 5.76), (8, 7.71), (8, 8.84), (8, 8.47), (8, 7.04), (8, 5.25), (19, 12.50), (8, 5.56), (8, 7.91), (8, 6.89)],
    }
    panels = []
    origins = [(40, 50), (430, 50), (40, 290), (430, 290)]
    titles = ["I · gần tuyến tính", "II · cong", "III · một điểm kéo đường", "IV · x gần như không đổi"]
    for (name, pts), (ox, oy), title in zip(sets.items(), origins, titles):
        def X(x): return ox + 30 + (x - 3) * 18
        def Y(y): return oy + 190 - (y - 2) * 13
        dots = "".join(f'<circle cx="{X(x):.1f}" cy="{Y(y):.1f}" r="5.5" fill="{BLUE}"/>' for x, y in pts)
        # regression line y = 3 + 0.5x
        x1, x2 = 4, 19
        line = f'<line x1="{X(x1):.1f}" y1="{Y(3+0.5*x1):.1f}" x2="{X(x2):.1f}" y2="{Y(3+0.5*x2):.1f}" stroke="{ORANGE}" stroke-width="2"/>'
        panels.append(f'''
        <rect x="{ox}" y="{oy}" width="360" height="220" fill="#fbfaf6" stroke="#e4ddd0"/>
        <text x="{ox+12}" y="{oy+22}" font-family="Segoe UI, Arial" font-size="15" font-weight="700" fill="#222">Tập {title}</text>
        <line x1="{ox+30}" y1="{oy+190}" x2="{ox+340}" y2="{oy+190}" stroke="#666"/>
        <line x1="{ox+30}" y1="{oy+40}" x2="{ox+30}" y2="{oy+190}" stroke="#666"/>
        {line}{dots}''')
    write("anscombe.svg", f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 820 530" role="img" aria-label="Anscombe quartet">
  <rect width="820" height="530" fill="#ffffff"/>
  <text x="20" y="28" font-family="Segoe UI, Arial" font-size="20" font-weight="700" fill="#222">Anscombe’s Quartet: thống kê gần giống, hình thì khác</text>
  {''.join(panels)}
  <text x="20" y="522" font-family="Segoe UI, Arial" font-size="13" fill="#666">Số liệu: Anscombe (1973). Trung bình, phương sai, tương quan và đường hồi quy gần như trùng nhau.</text>
</svg>''')


def svg_confusion():
    write("confusion-matrix.svg", f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 860 360" role="img" aria-label="Ma trận nhầm lẫn ví dụ mất cân bằng lớp">
  <rect width="860" height="360" fill="#ffffff"/>
  <text x="20" y="32" font-family="Segoe UI, Arial" font-size="20" font-weight="700" fill="#222">Mô hình “ai cũng hoàn thành”: Accuracy 95%, Recall lớp nguy cơ = 0</text>
  <g font-family="Segoe UI, Arial">
    <text x="250" y="78" text-anchor="middle" font-size="15" fill="#444">Dự báo hoàn thành</text>
    <text x="470" y="78" text-anchor="middle" font-size="15" fill="#444">Dự báo nguy cơ</text>
    <text x="70" y="150" font-size="15" fill="#444">Thật sự</text>
    <text x="70" y="172" font-size="15" fill="#444">hoàn thành</text>
    <text x="70" y="250" font-size="15" fill="#444">Thật sự</text>
    <text x="70" y="272" font-size="15" fill="#444">không hoàn thành</text>
    <rect x="160" y="100" width="180" height="90" fill="#EAF5EF" stroke="{GREEN}" stroke-width="2"/>
    <text x="250" y="142" text-anchor="middle" font-size="28" font-weight="700" fill="#1E6B40">950</text>
    <text x="250" y="168" text-anchor="middle" font-size="14" fill="#1E6B40">đúng · true negative</text>
    <rect x="360" y="100" width="180" height="90" fill="#F3F2EC" stroke="#8A8A8A" stroke-width="2"/>
    <text x="450" y="142" text-anchor="middle" font-size="28" font-weight="700" fill="#333">0</text>
    <text x="450" y="168" text-anchor="middle" font-size="14" fill="#333">false positive</text>
    <rect x="160" y="210" width="180" height="90" fill="#FBEAEA" stroke="{RED}" stroke-width="2"/>
    <text x="250" y="252" text-anchor="middle" font-size="28" font-weight="700" fill="{RED}">50</text>
    <text x="250" y="278" text-anchor="middle" font-size="14" fill="{RED}">bỏ sót · false negative</text>
    <rect x="360" y="210" width="180" height="90" fill="#F3F2EC" stroke="#8A8A8A" stroke-width="2"/>
    <text x="450" y="252" text-anchor="middle" font-size="28" font-weight="700" fill="#333">0</text>
    <text x="450" y="278" text-anchor="middle" font-size="14" fill="#333">true positive</text>
    <text x="580" y="150" font-size="16" fill="#222">Accuracy = 950/1000 = 95%</text>
    <text x="580" y="185" font-size="16" fill="#222">Recall lớp nguy cơ = 0/50 = 0</text>
    <text x="580" y="220" font-size="16" fill="#222">Precision: không xác định</text>
    <text x="580" y="255" font-size="16" fill="#222">vì mô hình không cảnh báo ai</text>
  </g>
</svg>''')


def svg_berkeley():
    write("berkeley-rates.svg", f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 860 360" role="img" aria-label="Tỷ lệ nhận Berkeley 1973 theo giới">
  <rect width="860" height="360" fill="#ffffff"/>
  <text x="20" y="32" font-family="Segoe UI, Arial" font-size="20" font-weight="700" fill="#222">Berkeley 1973: nhìn tổng hợp thì nam được nhận nhiều hơn</text>
  <text x="20" y="58" font-family="Segoe UI, Arial" font-size="14" fill="#666">Số liệu tổng hợp từ Bickel, Hammel và O’Connell (1975). Đây là tỷ lệ trên toàn bộ hồ sơ, chưa tách khoa.</text>
  <rect x="80" y="100" width="120" height="176" fill="{BLUE}"/>
  <rect x="260" y="136" width="120" height="140" fill="{ORANGE}"/>
  <text x="140" y="92" text-anchor="middle" font-family="Segoe UI, Arial" font-size="22" font-weight="700" fill="{BLUE}">44%</text>
  <text x="320" y="128" text-anchor="middle" font-family="Segoe UI, Arial" font-size="22" font-weight="700" fill="{ORANGE}">35%</text>
  <text x="140" y="300" text-anchor="middle" font-family="Segoe UI, Arial" font-size="16" fill="#222">Nam</text>
  <text x="320" y="300" text-anchor="middle" font-family="Segoe UI, Arial" font-size="16" fill="#222">Nữ</text>
  <text x="140" y="322" text-anchor="middle" font-family="Segoe UI, Arial" font-size="13" fill="#666">8.442 hồ sơ</text>
  <text x="320" y="322" text-anchor="middle" font-family="Segoe UI, Arial" font-size="13" fill="#666">4.321 hồ sơ</text>
  <rect x="470" y="100" width="350" height="200" rx="10" fill="#F3F2EC"/>
  <text x="490" y="136" font-family="Segoe UI, Arial" font-size="16" font-weight="700" fill="#222">Khi tách theo khoa</text>
  <text x="490" y="170" font-family="Segoe UI, Arial" font-size="15" fill="#333">Nam và nữ nộp vào các khoa khác nhau.</text>
  <text x="490" y="198" font-family="Segoe UI, Arial" font-size="15" fill="#333">Mỗi khoa có tỷ lệ nhận khác nhau.</text>
  <text x="490" y="226" font-family="Segoe UI, Arial" font-size="15" fill="#333">Ở nhiều khoa, tỷ lệ nhận của nữ không thấp hơn.</text>
  <text x="490" y="262" font-family="Segoe UI, Arial" font-size="15" fill="{RED}">Biến “khoa” làm đổi cách đọc hai tỷ lệ tổng.</text>
</svg>''')


def svg_feedback():
    write("lifecycle-loop.svg", f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 920 280" role="img" aria-label="Vòng đời từ dữ liệu tới quyết định rồi dữ liệu mới">
  <rect width="920" height="280" fill="#ffffff"/>
  <g font-family="Segoe UI, Arial" font-size="15" font-weight="700">
    <rect x="20" y="90" width="140" height="70" rx="10" fill="#F3F2EC" stroke="#8A8A8A" stroke-width="2"/>
    <text x="90" y="132" text-anchor="middle" fill="#333">Data</text>
    <rect x="190" y="90" width="150" height="70" rx="10" fill="#E4F2F5" stroke="{BLUE}" stroke-width="2"/>
    <text x="265" y="132" text-anchor="middle" fill="{BLUE}">Information</text>
    <rect x="370" y="90" width="150" height="70" rx="10" fill="#EAF5EF" stroke="{GREEN}" stroke-width="2"/>
    <text x="445" y="132" text-anchor="middle" fill="#1E6B40">Knowledge</text>
    <rect x="550" y="90" width="140" height="70" rx="10" fill="#FDF3E3" stroke="{ORANGE}" stroke-width="2"/>
    <text x="620" y="132" text-anchor="middle" fill="#8A5A08">Wisdom</text>
    <rect x="720" y="90" width="180" height="70" rx="10" fill="#F1EAFA" stroke="{PURPLE}" stroke-width="2"/>
    <text x="810" y="122" text-anchor="middle" fill="{PURPLE}">Quyết định</text>
    <text x="810" y="144" text-anchor="middle" fill="{PURPLE}" font-size="13">và theo dõi</text>
  </g>
  <g fill="{BLUE}">
    <polygon points="168,125 188,125 188,118 200,132 188,146 188,139 168,139"/>
    <polygon points="348,125 368,125 368,118 380,132 368,146 368,139 348,139"/>
    <polygon points="528,125 548,125 548,118 560,132 548,146 548,139 528,139"/>
    <polygon points="698,125 718,125 718,118 730,132 718,146 718,139 698,139"/>
  </g>
  <path d="M810 160 C810 230 90 230 90 160" fill="none" stroke="{PURPLE}" stroke-width="2.5"/>
  <polygon points="90,160 82,176 98,176" fill="{PURPLE}"/>
  <text x="450" y="258" text-anchor="middle" font-family="Segoe UI, Arial" font-size="15" fill="{PURPLE}">Wisdom của chu kỳ trước trở thành Data của chu kỳ sau</text>
</svg>''')


def svg_leakage():
    write("data-leakage.svg", f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 880 280" role="img" aria-label="Rò rỉ dữ liệu khi dùng điểm cuối kỳ để dự báo tuần 4">
  <rect width="880" height="280" fill="#ffffff"/>
  <text x="20" y="32" font-family="Segoe UI, Arial" font-size="20" font-weight="700" fill="#222">Data leakage: dùng thông tin chưa thể biết lúc ra quyết định</text>
  <line x1="60" y1="150" x2="820" y2="150" stroke="#444" stroke-width="3"/>
  <circle cx="140" cy="150" r="10" fill="{BLUE}"/>
  <circle cx="400" cy="150" r="10" fill="{ORANGE}"/>
  <circle cx="740" cy="150" r="10" fill="{GREEN}"/>
  <text x="140" y="190" text-anchor="middle" font-family="Segoe UI, Arial" font-size="15" fill="#222">Tuần 1</text>
  <text x="400" y="190" text-anchor="middle" font-family="Segoe UI, Arial" font-size="15" fill="#222">Tuần 4 · cần dự báo</text>
  <text x="740" y="190" text-anchor="middle" font-family="Segoe UI, Arial" font-size="15" fill="#222">Cuối kỳ · có điểm thi</text>
  <rect x="300" y="70" width="200" height="50" rx="8" fill="#FDF3E3" stroke="{ORANGE}"/>
  <text x="400" y="100" text-anchor="middle" font-family="Segoe UI, Arial" font-size="14" fill="#8A5A08">Chỉ được dùng dữ liệu tới đây</text>
  <rect x="620" y="70" width="220" height="50" rx="8" fill="#FBEAEA" stroke="{RED}"/>
  <text x="730" y="100" text-anchor="middle" font-family="Segoe UI, Arial" font-size="14" fill="{RED}">Điểm cuối kỳ chưa tồn tại</text>
  <text x="20" y="250" font-family="Segoe UI, Arial" font-size="15" fill="#333">Nếu đưa điểm cuối kỳ vào mô hình tuần 4, độ chính xác có thể rất cao, nhưng câu trả lời ấy không dùng được.</text>
</svg>''')


def svg_day_traces():
    write("day-traces.svg", f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 920 300" role="img" aria-label="Dấu vết dữ liệu trong một ngày">
  <rect width="920" height="300" fill="#ffffff"/>
  <g font-family="Segoe UI, Arial">
    <rect x="20" y="40" width="200" height="220" rx="12" fill="#E4F2F5"/>
    <text x="120" y="90" text-anchor="middle" font-size="18" font-weight="700" fill="{BLUE}">Điện thoại</text>
    <text x="120" y="130" text-anchor="middle" font-size="14" fill="#1F5F73">giấc ngủ, bước chân,</text>
    <text x="120" y="152" text-anchor="middle" font-size="14" fill="#1F5F73">ứng dụng đã mở</text>
    <rect x="245" y="40" width="200" height="220" rx="12" fill="#F1EAFA"/>
    <text x="345" y="90" text-anchor="middle" font-size="18" font-weight="700" fill="{PURPLE}">Mạng xã hội</text>
    <text x="345" y="130" text-anchor="middle" font-size="14" fill="#553582">xem gì, dừng bao lâu,</text>
    <text x="345" y="152" text-anchor="middle" font-size="14" fill="#553582">thích chủ đề nào</text>
    <rect x="470" y="40" width="200" height="220" rx="12" fill="#FDF3E3"/>
    <text x="570" y="90" text-anchor="middle" font-size="18" font-weight="700" fill="#8A5A08">Di chuyển</text>
    <text x="570" y="130" text-anchor="middle" font-size="14" fill="#8A5A08">vị trí, quãng đường,</text>
    <text x="570" y="152" text-anchor="middle" font-size="14" fill="#8A5A08">thời gian đi</text>
    <rect x="695" y="40" width="200" height="220" rx="12" fill="#EAF5EF"/>
    <text x="795" y="90" text-anchor="middle" font-size="18" font-weight="700" fill="#1E6B40">Mua sắm</text>
    <text x="795" y="130" text-anchor="middle" font-size="14" fill="#1E6B40">đã xem, đã mua,</text>
    <text x="795" y="152" text-anchor="middle" font-size="14" fill="#1E6B40">lúc nào, bao nhiêu</text>
  </g>
</svg>''')


if __name__ == "__main__":
    svg_dikw()
    svg_crisp()
    svg_two_means()
    svg_hist()
    svg_anscombe()
    svg_confusion()
    svg_berkeley()
    svg_feedback()
    svg_leakage()
    svg_day_traces()
    download_images()
    print("xong")
