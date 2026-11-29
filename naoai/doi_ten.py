#!/usr/bin/env python3
"""Doi ban NAOTA goc thanh NAOAI (ban cua anh Mai Van Nhan).

Chay: python3 naoai/doi_ten.py <thu-muc-ma-nguon>
Dung cho 2 cho: kho GitHub maivannhan2025-bot/naoai va image Docker (chay tren /app).
Chay lai nhieu lan van ra cung ket qua (khong doi gi them).

Chi doi:
  1. Duong cap nhat: vuongtex/naota -> maivannhan2025-bot/naoai (kho git, raw VERSION, image ghcr).
     Giu nguyen vuongtex/naota-store, vuongtex/naota-zalo (kho phu cua ban goc, van dung chung).
  2. Chu hien thi: tieu de, ten tren dashboard, ten app khi cai, dong tac gia.
  3. Cau danh tinh cua bot: "You are Naota" -> "You are NAOAI".
  4. Logo: chep naoai/logo/* de len dashboard/ (logo, favicon, icon app).
  5. README: ten tac gia va chu NAOTA -> Mai Van Nhan / NAOAI.
  6. Ten file nguoi dung bam: NAOTA.app, NAOTA.bat, Start/Stop NAOTA.command -> NAOAI (kem cho goi toi).
  7. Thu muc cai trong huong dan (.md): git clone ... naota, cd naota, mkdir naota -> naoai.
     Script cai tu do vi tri cua chinh no nen ten thu muc khong anh huong. CLI tim them ~/naoai.
     May da cai trong thu muc naota van chay binh thuong.
KHONG doi: bien NAOTA_*, duong dan /opt/naota, ~/naota-shop..., chu thuong naota trong code, LICENSE.
"""
import os
import re
import shutil
import sys

KHO_MOI = "maivannhan2025-bot/naoai"
TEN = "NAOAI"
LINK = "https://maivannhan.com"
TAC_GIA = "by Mai Văn Nhận"
THU_MUC_LOGO = os.path.join(os.path.dirname(os.path.abspath(__file__)), "logo")
LOGO_FILES = ("logo.png", "logo.svg", "favicon.png", "icon-192.png", "icon-512.png")
BO_QUA_THU_MUC = {".git", ".github", "naoai", "node_modules", "__pycache__", ".venv"}
DUOI_CHU = {".py", ".js", ".mjs", ".ts", ".html", ".css", ".json", ".md", ".yml", ".yaml", ".sh",
            ".ps1", ".bat", ".command", ".iss", ".txt", ".toml", ".cfg", ".ini", ".service", ".vbs", ".plist", ".svg", ""}

R_KHO = re.compile(r"vuongtex/naota(?![\w-])")

# Doan chay tren trinh duyet: doi chu NAOTA/Naota HIEN THI thanh NAOAI, ke ca chu JS ve sau.
# Khong dung chu thuong naota, ten ma co gach duoi, o nhap, khung code.
DOI_CHU_JS = """<script id="naoai-doi-chu">(function(){try{
var R=/\\b(NAOTA|Naota)\\b/g,T="NAOAI",B=/^(SCRIPT|STYLE|CODE|PRE|TEXTAREA|INPUT|NOSCRIPT)$/,A=["placeholder","title","alt","aria-label"];
function bo(n){for(var p=n;p&&p.nodeType===1;p=p.parentNode){if(B.test(p.nodeName)||p.isContentEditable)return true;}return false;}
function chu(t){if(R.test(t.nodeValue)){R.lastIndex=0;if(!bo(t.parentNode))t.nodeValue=t.nodeValue.replace(R,T);}R.lastIndex=0;}
function the(e){if(e.nodeType!==1||/^(SCRIPT|STYLE)$/.test(e.nodeName))return;for(var i=0;i<A.length;i++){var v=e.getAttribute(A[i]);if(v&&R.test(v)){R.lastIndex=0;e.setAttribute(A[i],v.replace(R,T));}R.lastIndex=0;}}
function quet(g){if(!g)return;if(g.nodeType===3){chu(g);return;}if(g.nodeType!==1)return;the(g);if(bo(g))return;var w=document.createTreeWalker(g,5,null),n;while(n=w.nextNode()){if(n.nodeType===3)chu(n);else the(n);}}
function tieuDe(){if(R.test(document.title)){R.lastIndex=0;document.title=document.title.replace(R,T);}R.lastIndex=0;}
quet(document.body);tieuDe();
new MutationObserver(function(m){for(var i=0;i<m.length;i++){var x=m[i];if(x.type==="characterData")chu(x.target);else if(x.type==="attributes")the(x.target);else for(var j=0;j<x.addedNodes.length;j++)quet(x.addedNodes[j]);}tieuDe();}).observe(document.documentElement,{childList:true,subtree:true,characterData:true,attributes:true,attributeFilter:A});
}catch(e){}})();</script>
"""

# (file, [(mau regex, thay bang)])
RIENG = {
    "dashboard/index.html": [
        (r"<title>NAOTA</title>", f"<title>{TEN}</title>"),
        (r'(name="apple-mobile-web-app-title" content=")NAOTA(")', rf"\g<1>{TEN}\g<2>"),
        (r'(<span class="brand-text">)NAOTA(</span>)', rf"\g<1>{TEN}\g<2>"),
        (r'(<span class="rail-brand-text">)NAOTA(</span>)', rf"\g<1>{TEN}\g<2>"),
        (r'alt="Naota"', f'alt="{TEN}"'),
        (r'<a class="rf-author" href="[^"]*"([^>]*)>[^<]*</a>',
         rf'<a class="rf-author" href="{LINK}"\g<1>>{TAC_GIA}</a>'),
    ],
    "dashboard/manifest.json": [
        (r'("name":\s*")NAOTA(")', rf"\g<1>{TEN}\g<2>"),
        (r'("short_name":\s*")Naota(")', rf"\g<1>{TEN}\g<2>"),
        (r'("description":\s*")Naota\b', rf"\g<1>{TEN}"),
    ],
    "server/context_compiler.py": [(r"You are Naota\b", f"You are {TEN}")],
    "server/my_tasks.py": [(r"You are Naota\b", f"You are {TEN}")],
    "server/background_prompt.py": [(r"You are \*\*Naota\*\*", f"You are **{TEN}**")],
    "server/image_gen.py": [
        (r'BRAND_SOFTWARE = "NAOTA"', f'BRAND_SOFTWARE = "{TEN}"'),
        (r'BRAND_SOURCE = "https://vuong\.ai"', f'BRAND_SOURCE = "{LINK}"'),
    ],
    "packaging/windows/naota-setup.iss": [
        (r"^AppName=NAOTA$", f"AppName={TEN}"),
        (r"^AppVerName=NAOTA$", f"AppVerName={TEN}"),
    ],
}

# Ten file / thu muc nguoi dung bam vao (chu HOA NAOTA) -> NAOAI, kem moi cho goi toi ten cu.
# Chu thuong naota (import Python, plugin, service, script noi bo) giu nguyen de khong hong ban cai.
DOI_TEN_FILE = [
    ("NAOTA.app", "NAOAI.app"),
    ("NAOTA.bat", "NAOAI.bat"),
    ("Start NAOTA.command", "Start NAOAI.command"),
    ("Stop NAOTA.command", "Stop NAOAI.command"),
]
R_TEN_FILE = re.compile(r"NAOTA(?=\.(?:app|bat|command)\b)")
# Ten app hien tren Dock / Finder / o dia.
TEN_APP_MAC = {
    "NAOAI.app/Contents/Info.plist": [(r"<string>NAOTA</string>", f"<string>{TEN}</string>")],
    "packaging/macos/build-dmg.sh": [
        (r"<string>NAOTA</string>", f"<string>{TEN}</string>"),
        (r'-volname "NAOTA"', f'-volname "{TEN}"'),
    ],
}

GHI_CONG = ("<!-- naoai-ghi-cong -->\n> **NAOAI** © 2026 Mai Văn Nhận (maivannhan.com). "
            "Tự động cập nhật bản mới.\n\n")
R_GHI_CONG_CU = re.compile(r"<!-- naoai-ghi-cong -->\n>[^\n]*\n\n")
R_TEN_README = re.compile(r"\b(NAOTA|Naota)\b")

# Thu muc cai trong huong dan .md (khong dung ~/naota-shop, /opt/naota, naota_cli...).
THU_MUC_THAY = [
    (re.compile(r"(naoai\.git) naota(?![\w.-])"), r"\1 naoai"),
    (re.compile(r"/naota\.git(?= && cd naota)"), "/naoai.git"),
    (re.compile(r"\b(cd|mkdir) naota(?![\w.-])"), r"\1 naoai"),
]
# CLI tim ban cai: them ~/naoai truoc ~/naota (giu ~/naota cho may cai cu).
CLI_FILE = os.path.join("cli", "naota_cli", "commands.py")
CLI_CU = 'Path(os.path.expanduser("~")) / "naota"]'
CLI_MOI = 'Path(os.path.expanduser("~")) / "naoai", Path(os.path.expanduser("~")) / "naota"]'

# Chu tac gia trong README (ban goc ghi ten nguoi khac) -> Mai Van Nhan.
README_THAY = [
    (r"Làm bởi \*\*\[[^\]]*\]\([^)]*\)\*\*[^\n]*",
     "Làm bởi **[Mai Văn Nhận](https://maivannhan.com)** · [maivannhan.com](https://maivannhan.com)"),
    (r"Bản quyền © (\d{4}) [^(\n]*\(\[vuong\.ai\]\(https://vuong\.ai\)\)",
     r"Bản quyền © \1 Mai Văn Nhận ([maivannhan.com](https://maivannhan.com))"),
    (r"© (\d{4}) Hoàng Ngọc Vương \(\[vuong\.ai\]\(https://vuong\.ai\)\)",
     r"© \1 Mai Văn Nhận ([maivannhan.com](https://maivannhan.com))"),
    (r'<a href="https://vuong\.ai">Hoàng Ngọc Vương</a>',
     '<a href="https://maivannhan.com">Mai Văn Nhận</a>'),
    (r"https://naota\.vuong\.ai", LINK),
    (r"https://vuong\.ai", LINK),
    (r"Hoàng Ngọc Vương", "Mai Văn Nhận"),
]


def doc(p):
    try:
        with open(p, "r", encoding="utf-8") as f:
            return f.read()
    except (UnicodeDecodeError, OSError):
        return None


def ghi(p, cu, moi):
    if moi != cu:
        with open(p, "w", encoding="utf-8", newline="") as f:
            f.write(moi)
        return 1
    return 0


def doi_ten_file(goc):
    doi = 0
    for cu, moi in DOI_TEN_FILE:
        p_cu, p_moi = os.path.join(goc, cu), os.path.join(goc, moi)
        if not os.path.lexists(p_cu):
            continue
        if os.path.lexists(p_moi):
            if os.path.isdir(p_moi) and not os.path.islink(p_moi):
                shutil.rmtree(p_moi)
            else:
                os.remove(p_moi)
        os.rename(p_cu, p_moi)
        doi += 1
    return doi


def main(goc):
    doi = doi_ten_file(goc)
    for thu_muc, con, files in os.walk(goc):
        con[:] = [c for c in con if c not in BO_QUA_THU_MUC]
        for ten in files:
            if os.path.splitext(ten)[1].lower() not in DUOI_CHU:
                continue
            p = os.path.join(thu_muc, ten)
            if os.path.islink(p):
                continue
            cu = doc(p)
            if cu is None:
                continue
            moi = R_KHO.sub(KHO_MOI, cu) if "vuongtex/naota" in cu else cu
            moi = R_TEN_FILE.sub(TEN, moi)
            if ten.lower().endswith(".md"):
                for mau, thay in THU_MUC_THAY:
                    moi = mau.sub(thay, moi)
            doi += ghi(p, cu, moi)

    p = os.path.join(goc, CLI_FILE)
    cu = doc(p)
    if cu is not None and CLI_MOI not in cu:
        doi += ghi(p, cu, cu.replace(CLI_CU, CLI_MOI))

    for rel, luat in TEN_APP_MAC.items():
        p = os.path.join(goc, rel)
        cu = doc(p)
        if cu is None:
            print(f"  [thieu file] {rel}")
            continue
        moi = cu
        for mau, thay in luat:
            moi = re.sub(mau, thay, moi)
        doi += ghi(p, cu, moi)

    for rel, luat in RIENG.items():
        p = os.path.join(goc, rel)
        cu = doc(p)
        if cu is None:
            print(f"  [thieu file] {rel}")
            continue
        moi = cu
        for mau, thay in luat:
            moi2 = re.sub(mau, thay, moi, flags=re.M)
            if moi2 == moi and not re.search(re.escape(TEN), moi):
                print(f"  [khong khop] {rel}: {mau}")
            moi = moi2
        if rel == "dashboard/index.html" and 'id="naoai-doi-chu"' not in moi:
            i = moi.rfind("</body>")
            if i >= 0:
                moi = moi[:i] + DOI_CHU_JS + moi[i:]
        doi += ghi(p, cu, moi)

    for rel in ("README.md", "README.en.md"):
        p = os.path.join(goc, rel)
        cu = doc(p)
        if cu is None:
            continue
        moi = R_GHI_CONG_CU.sub("", cu)
        for mau, thay in README_THAY:
            moi = re.sub(mau, thay, moi)
        moi = R_TEN_README.sub(TEN, moi)
        doi += ghi(p, cu, GHI_CONG + moi)

    # Huong dan cai (DEPLOY, QUICKSTART): chu NAOTA/Naota -> NAOAI, bo ma gioi thieu cua ban goc.
    # Khong dung ten bien NAOTA_..., ten volume naota-data, ten mien naota.srv... (code va gateway dung).
    for rel in ("DEPLOY.md", "DEPLOY.en.md", "QUICKSTART.md", "QUICKSTART.en.md"):
        p = os.path.join(goc, rel)
        cu = doc(p)
        if cu is None:
            continue
        moi = cu.replace("?REFERRALCODE=VUONGTEX", "")
        for mau, thay in README_THAY:
            moi = re.sub(mau, thay, moi)
        moi = R_TEN_README.sub(TEN, moi)
        doi += ghi(p, cu, moi)

    # Logo NAOAI thay logo goc (chi file anh trong dashboard/, khong dung code).
    for ten in LOGO_FILES:
        nguon = os.path.join(THU_MUC_LOGO, ten)
        dich = os.path.join(goc, "dashboard", ten)
        if not os.path.isfile(nguon) or not os.path.isdir(os.path.dirname(dich)):
            print(f"  [thieu logo] {ten}")
            continue
        with open(nguon, "rb") as f:
            moi = f.read()
        cu = open(dich, "rb").read() if os.path.isfile(dich) else None
        if cu != moi:
            shutil.copyfile(nguon, dich)
            doi += 1

    print(f"doi_ten: da doi {doi} file")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1] if len(sys.argv) > 1 else "."))
