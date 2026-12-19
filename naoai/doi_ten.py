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
  8. O cai dat compose: khach go NAOAI_*, may cai bang NAOTA_* van chay (${NAOAI_X:-${NAOTA_X:-...}}).
     Ten mac dinh naoai: container naoai, link naoai.srvXXXX.hstgr.cloud. Them start-naoai.bat,
     stop-naoai.bat, get-naoai.sh, get-naoai.ps1 (goi lai ban goc). Huong dan ghi ten moi.
  9. Ten mac dinh workspace_name "NAOTA" cung trong code (server/config.py, main.py, dashboard/*.js,
     placeholder bo cai, tieu de FastAPI, thong bao): MAC_DINH_TEN, doi bam ngu canh -> NAOAI.
     May da luu ten "NAOTA" trong settings: KHONG tu doi du lieu nguoi dung (xem naoai/va-loi/README.md).
KHONG doi (doi la hong may khach): ten service naota, volume naota-data, mang naota-web,
  systemd naota.service, /opt/naota, bien NAOTA_* khi cai thang bang install.sh (code doc ten do),
  chu thuong naota trong code, LICENSE.
"""
import glob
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
        (r"""BRAND_SOFTWARE = (['"])NAOTA\1""", f'BRAND_SOFTWARE = "{TEN}"'),
        # BRAND_SOURCE giu vuong.ai: day la nguon goc phan mem ghi trong anh tao ra (thong tin quan ly quyen).
    ],
    "packaging/windows/naota-setup.iss": [
        (r"^AppName=NAOTA$", f"AppName={TEN}"),
        (r"^AppVerName=NAOTA$", f"AppVerName={TEN}"),
        # Anh Nhan la nguoi phat hanh; dong ban quyen giu ten tac gia goc.
        (r"^AppPublisher=Hoang Ngoc Vuong$",
         "AppPublisher=Mai Van Nhan\nAppCopyright=Copyright (c) 2026 Hoang Ngoc Vuong (vuong.ai). Published by Mai Van Nhan"),
        (r"^VersionInfoCompany=Hoang Ngoc Vuong$",
         "VersionInfoCompany=Mai Van Nhan\nVersionInfoCopyright=Copyright (c) 2026 Hoang Ngoc Vuong (vuong.ai)"),
    ],
}

# Ten mac dinh NAOTA nam cung trong code (o nhap, gia tri tra ve cho dashboard, tieu de, thong bao).
# Script doi chu tren trinh duyet BO QUA o INPUT nen "Ten NAOAI cua ban" van hien NAOTA tren may moi.
# Moi luat bam dung ngu canh (workspace_name / brand / title / X-Title), KHONG dung bien NAOTA_*,
# ten service naota, duong dan, LICENSE. Luat khong khop (ma goc doi cho) chi in canh bao, khong lam hong dong bo.
# (file hoac "dashboard/*.js", [(mau regex, thay bang)])
MAC_DINH_TEN = [
    ("server/config.py", [(r'("workspace_name":\s*)"NAOTA"', rf'\g<1>"{TEN}"')]),
    ("server/main.py", [
        (r'FastAPI\(title="NAOTA"\)', f'FastAPI(title="{TEN}")'),
        (r'(cfg\.get\("workspace_name"\) or )"NAOTA"', rf'\g<1>"{TEN}"'),
        (r'(patch\["workspace_name"\] or )"NAOTA"', rf'\g<1>"{TEN}"'),
        (r'(os\.getenv\("WORKSPACE_NAME", )"NAOTA"', rf'\g<1>"{TEN}"'),
        (r'(\bbrand = (?:str\([^\n]*\) or )?)"NAOTA"', rf'\g<1>"{TEN}"'),
        (r'f"NAOTA v\{rel', f'f"{TEN} v{{rel'),
    ]),
    ("server/messenger_oauth.py", [
        (r'(def privacy_html\(brand: str = )"NAOTA"', rf'\g<1>"{TEN}"'),
        (r'(str\(brand or )"NAOTA"', rf'\g<1>"{TEN}"'),
    ]),
    ("server/totp.py", [(r'(ten_workspace: str = )"NAOTA"', rf'\g<1>"{TEN}"')]),
    ("server/engine.py", [(r'("X-Title":\s*)"NAOTA"', rf'\g<1>"{TEN}"')]),
    ("server/oauth_mcp.py", [(r'("client_name":\s*)"NAOTA"', rf'\g<1>"{TEN}"')]),
    # Cau khach nhin / nghe thay o tang may chu (trang chia se, thong bao cap nhat, loi, giong noi cua bot).
    ("server/*.py", [
        (r"(chia sẻ từ |shared from )NAOTA", rf"\g<1>{TEN}"),
        (r"Bản cập nhật NAOTA mới", f"Bản cập nhật {TEN} mới"),
        (r"A new NAOTA update", f"A new {TEN} update"),
        (r"Skill hệ thống của NAOTA", f"Skill hệ thống của {TEN}"),
        (r"This is a NAOTA system skill", f"This is a {TEN} system skill"),
        (r"KHỞI ĐỘNG LẠI NAOTA:", f"KHỞI ĐỘNG LẠI {TEN}:"),
        (r"RESTART NAOTA:", f"RESTART {TEN}:"),
        (r"trong NAOTA, hệ trợ lý", f"trong {TEN}, hệ trợ lý"),
        (r"working within NAOTA\.", f"working within {TEN}."),
    ]),
    # Chu giao dien (i18n): hop thoai confirm/alert va thong bao he dieu hanh khong di qua script doi chu DOM.
    # Chi doi gia tri chu NAOTA/Naota (khoa luon chu thuong), khong dung NAOTA_*.
    ("dashboard/i18n/*.json", [(r"\b(?:NAOTA|Naota)\b(?!_)", TEN)]),
    ("dashboard/*.js", [
        (r'(workspace_name\s*\|\|\s*)"NAOTA"', rf'\g<1>"{TEN}"'),
        (r'(\.value\.trim\(\)\s*\|\|\s*)"NAOTA"', rf'\g<1>"{TEN}"'),
        (r'(<span class="upd-name">)NAOTA(</span>)', rf'\g<1>{TEN}\g<2>'),
        (r'(<span class="gcard-name">)NAOTA(</span>)', rf'\g<1>{TEN}\g<2>'),
    ]),
    ("dashboard/index.html", [(r'(id="wzWsName" placeholder=")NAOTA(")', rf'\g<1>{TEN}\g<2>')]),
    # Hop thoai / thong bao he dieu hanh khach nhin thay (khong dong vao install.sh, naota-autostart.sh: ban va 01 can nguyen dong).
    ("bin/naota-start.sh", [(r'(display alert )"NAOTA"', rf'\g<1>"{TEN}"')]),
    ("bin/naota-stop.sh", [(r'echo "NAOTA stopped\."', f'echo "{TEN} stopped."')]),
]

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

# File bo cai desktop co chu hien ra cho khach luc tai, cai, go.
BO_CAI_HIEN_CHU = (
    "packaging/windows/naota-setup.iss",
    "packaging/windows/bootstrap.ps1",
    "packaging/windows/get-naota.ps1",
    "packaging/macos/bootstrap.sh",
    "packaging/macos/build-dmg.sh",
    "packaging/macos/get-naota.sh",
    "packaging/macos/launcher.sh",
)
BO_CAI_GIU = ("/Naota", "\\Naota", '"Naota"', "'Naota'", "DefaultDirName", "OutputBaseFilename")
R_CHU_BO_CAI = re.compile(r"\b(?:NAOTA|Naota)\b(?!_)")

GHI_CONG = ("<!-- naoai-ghi-cong -->\n> **NAOAI** do Mai Văn Nhận (maivannhan.com) phát hành, dựa trên phần mềm miễn phí "
            "NAOTA của Hoàng Ngọc Vương (vuong.ai). Bản quyền phần mềm gốc thuộc Hoàng Ngọc Vương, xem LICENSE. "
            "NAOAI được tặng miễn phí; học phí khoá học của Nhận là phí hướng dẫn cài đặt, không phải phí phần mềm. "
            "Tự động cập nhật theo bản mới.\n>\n> *NAOAI is published free of charge by Mai Van Nhan, based on NAOTA "
            "by Hoang Ngoc Vuong (vuong.ai), who holds the copyright of the original software. See LICENSE.*\n\n")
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

# Chu tac gia trong README: GIU ten tac gia goc Hoang Ngoc Vuong o cho ban quyen (Luat SHTT Dieu 28
# khoan 1, 6, 7: khong doi ten tac gia, khong doi thong tin quan ly quyen). Anh Nhan dung ten nguoi phat hanh.
# Chay SAU khi doi chu NAOTA -> NAOAI, de cac chu "NAOTA" chen vao duoi day duoc giu nguyen.
README_THAY = [
    (r"Làm bởi \*\*\[[^\]]*\]\([^)]*\)\*\*[^\n]*",
     "Phát hành bởi **[Mai Văn Nhận](https://maivannhan.com)** · phần mềm gốc NAOTA của "
     "**[Hoàng Ngọc Vương](https://vuong.ai)**"),
    (r"Bản quyền © (\d{4}) Hoàng Ngọc Vương \(\[vuong\.ai\]\(https://vuong\.ai\)\)\. Bảo lưu mọi quyền\.[^\n]*",
     r"Phần mềm gốc NAOTA: Bản quyền © \1 Hoàng Ngọc Vương ([vuong.ai](https://vuong.ai)). Bảo lưu mọi quyền. "
     r"NAOAI là bản đổi tên do Mai Văn Nhận ([maivannhan.com](https://maivannhan.com)) phát hành miễn phí. "
     r"Thành viên cộng đồng được tải về, cài đặt và dùng miễn phí. Xem [LICENSE](LICENSE)."),
    (r"https://naota\.vuong\.ai", LINK),
]

# O compose: ${NAOTA_X} / ${NAOTA_X:-md} chua boc (bo qua $${...} cua shell va ${NAOTA...} da long ben trong).
R_BIEN_COMPOSE = re.compile(r"(?<![\$\w-])\$\{NAOTA_([A-Z0-9_]+)(:-([^{}]*))?\}")
R_BIEN_DA_DOI = re.compile(r"\$\{NAOAI_([A-Z0-9_]+):-\$\{NAOTA_")
# Chu trong huong dan cai (chi doi tren dong khong phai cai thang / systemd).
HUONG_DAN_THAY = [
    ("naota.<hostname-vps>", "naoai.<hostname-vps>"),
    ("naota.srv", "naoai.srv"),
    ("naota.tencuaban", "naoai.tencuaban"),
    ("naota.yourname", "naoai.yourname"),
    ("naota-gateway", "naoai-gateway"),
    ("naota-watchtower", "naoai-watchtower"),
    ("get-naota.", "get-naoai."),
    ("start-naota.vbs", "start-naoai.bat"),
    ("start-naota.bat", "start-naoai.bat"),
    ("stop-naota.bat", "stop-naoai.bat"),
    ("routers.naota.", "routers.naoai."),
    ("naota-shop", "naoai-shop"),
    ("naota-canhan", "naoai-canhan"),
    ("repo `naota` → **Packages** → `naota`", "repo `naoai` → **Packages** → `naoai`"),
]
GIU_DONG = ("install.sh", ".service", "journalctl", "systemctl")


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
        shutil.move(p_cu, p_moi)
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
        moi = R_TEN_README.sub(TEN, moi)
        for mau, thay in README_THAY:
            moi = re.sub(mau, thay, moi)
        doi += ghi(p, cu, GHI_CONG + moi)

    # O cai dat trong file compose: khach go NAOAI_*; may da cai bang ten cu NAOTA_* van chay.
    # ${NAOTA_X:-mac_dinh} -> ${NAOAI_X:-${NAOTA_X:-mac_dinh}}. Chi doi phia compose, code trong
    # container van doc NAOTA_* nhu cu (khoa ben trai giu nguyen, $${...} cua shell giu nguyen).
    # Ten mac dinh naota -> naoai: container, watchtower, gateway va link naoai.srvXXXX.hstgr.cloud.
    # Giu: volume naota-data (du lieu may da cai), mang naota-web, ten service naota.
    bien_compose = set()
    for ten in sorted(os.listdir(goc)):
        if not (ten.startswith("docker-compose") and ten.endswith((".yml", ".yaml"))):
            continue
        p = os.path.join(goc, ten)
        cu = doc(p)
        if cu is None:
            continue

        def _bien(m):
            bien, md = m.group(1), m.group(3)
            bien_compose.add(bien)
            if md is None:
                return "${NAOAI_%s:-${NAOTA_%s}}" % (bien, bien)
            if bien == "NAME" and md == "naota":
                md = "naoai"
            return "${NAOAI_%s:-${NAOTA_%s:-%s}}" % (bien, bien, md)

        moi = R_BIEN_COMPOSE.sub(_bien, cu)
        for m in R_BIEN_DA_DOI.finditer(moi):
            bien_compose.add(m.group(1))
        moi = moi.replace("$${NAOTA_NAME:-naota}", "$${NAOTA_NAME:-naoai}")
        moi = moi.replace("naota.srv", "naoai.srv").replace("routers.naota.", "routers.naoai.")
        # Gateway: ban mac dinh (ten naoai) van xin chung chi cho ten srvXXXX.hstgr.cloud tran.
        moi = moi.replace('[ "$$N" = "naota" ]', '[ "$$N" = "naoai" ]')
        doi += ghi(p, cu, moi)

    # Dong ghi chu (#) trong compose khach doc khi cai: NAOTA -> NAOAI, ten o NAOTA_* -> NAOAI_*.
    # Chi dong bat dau bang #, khong dung code; volume naota-data, mang naota-web giu nguyen.
    R_O_GC = re.compile(r"\bNAOTA_(" + "|".join(sorted(bien_compose, key=len, reverse=True)) + r")(?![A-Z0-9_])") if bien_compose else None
    GHI_CHU_THAY = HUONG_DAN_THAY + [("naota.<vps-hostname>", "naoai.<vps-hostname>"), ("naota-home", "naoai-home"),
                                     ("naota-ca-nhan", "naoai-ca-nhan"), ("naota-guard", "naoai-guard"), ('"naota"', '"naoai"'),
                                     ("tự BẬT NAOTA_REQUIRE_LOGIN", "tự BẬT chế độ bắt đăng nhập")]
    for ten in sorted(os.listdir(goc)):
        if not (ten.startswith("docker-compose") and ten.endswith((".yml", ".yaml"))):
            continue
        p = os.path.join(goc, ten)
        cu = doc(p)
        if cu is None:
            continue
        dong = []
        for d in cu.split("\n"):
            if d.lstrip().startswith("#"):
                if R_O_GC:
                    d = R_O_GC.sub(r"NAOAI_\1", d)
                for a, b in GHI_CHU_THAY:
                    d = d.replace(a, b)
                d = R_TEN_README.sub(TEN, d)
            dong.append(d)
        doi += ghi(p, cu, "\n".join(dong))

    p = os.path.join(goc, "env.example")
    cu = doc(p)
    if cu is not None:
        doi += ghi(p, cu, cu.replace("WORKSPACE_NAME=NAOTA", f"WORKSPACE_NAME={TEN}"))

    # Ten script khach go: them ban mang ten naoai (goi lai ban goc, ban goc giu nguyen).
    for rel, noi_dung in (
        ("start-naoai.bat", '@echo off\r\nREM NAOAI - chay nen. Tat: stop-naoai.bat\r\ncall "%~dp0start-naota.bat" %*\r\n'),
        ("stop-naoai.bat", '@echo off\r\nREM NAOAI - tat server\r\ncall "%~dp0stop-naota.bat" %*\r\n'),
    ):
        if os.path.exists(os.path.join(goc, rel.replace("naoai", "naota"))):
            p = os.path.join(goc, rel)
            try:
                with open(p, "r", encoding="utf-8", newline="") as f:
                    cu = f.read()
            except OSError:
                cu = None
            doi += ghi(p, cu, noi_dung)
    # Bo cai desktop: chu NAOTA/Naota hien tren man hinh -> NAOAI. Giu dong co duong dan thu muc
    # may da cai (~/Naota, %USERPROFILE%\\Naota), thu muc cai Windows, ten file build ra.
    for rel in BO_CAI_HIEN_CHU:
        p = os.path.join(goc, rel)
        cu = doc(p)
        if cu is None:
            continue
        dong = []
        for d in cu.split("\n"):
            if not any(g in d for g in BO_CAI_GIU):
                d = R_CHU_BO_CAI.sub(TEN, d)
            dong.append(d)
        doi += ghi(p, cu, "\n".join(dong))

    for rel in ("packaging/macos/get-naota.sh", "packaging/windows/get-naota.ps1"):
        cu = doc(os.path.join(goc, rel))
        if cu is None:
            continue
        p = os.path.join(goc, rel.replace("get-naota", "get-naoai"))
        doi += ghi(p, doc(p), cu.replace("get-naota", "get-naoai").replace("/desktop/Naota-", "/desktop/NAOAI-"))
        if rel.endswith(".sh"):
            os.chmod(p, 0o755)

    # Huong dan cai (DEPLOY, QUICKSTART): chu NAOTA/Naota -> NAOAI, bo ma gioi thieu cua ban goc,
    # ten o compose NAOTA_* -> NAOAI_*, ten mien vi du naota.* -> naoai.*, ten script -> naoai.
    # Giu NAOTA_* o dong cai khong Docker (install.sh, bang bien chay tay) vi code doc dung ten do.
    R_O = re.compile(r"\bNAOTA_(" + "|".join(sorted(bien_compose, key=len, reverse=True)) + r"|ADMIN_\*)(?![A-Z0-9_])") if bien_compose else None
    for rel in ("DEPLOY.md", "DEPLOY.en.md", "QUICKSTART.md", "QUICKSTART.en.md"):
        p = os.path.join(goc, rel)
        cu = doc(p)
        if cu is None:
            continue
        moi = cu.replace("?REFERRALCODE=VUONGTEX", "")
        for mau, thay in README_THAY:
            moi = re.sub(mau, thay, moi)
        moi = R_TEN_README.sub(TEN, moi)
        dong = []
        for d in moi.split("\n"):
            if not any(g in d for g in GIU_DONG):
                if R_O:
                    d = R_O.sub(r"NAOAI_\1", d)
                for a, b in HUONG_DAN_THAY:
                    d = d.replace(a, b)
            dong.append(d)
        doi += ghi(p, cu, "\n".join(dong))

    # Ten mac dinh "NAOTA" cung trong code -> NAOAI (o nhap, gia tri mac dinh, tieu de, thong bao).
    for rel, luat in MAC_DINH_TEN:
        dich = sorted(glob.glob(os.path.join(goc, rel))) if "*" in rel else [os.path.join(goc, rel)]
        if not dich:
            print(f"  [thieu file] {rel}")
        for p in dich:
            cu = doc(p)
            if cu is None:
                print(f"  [thieu file] {os.path.relpath(p, goc)}")
                continue
            moi = cu
            for mau, thay in luat:
                moi = re.sub(mau, thay, moi)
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
