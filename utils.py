import requests
import time
from bs4 import BeautifulSoup
import unicodedata
import json
from pathlib import Path

IGNORE = ("ζημια", "σπασμεν", "ανταλ", "icloud", "ζητειται", "μονο το κουτι", "αναζητω",
          "αναζητειται")

SAFE_PHRASES = (
    "οχι ανταλλαγες",
    "οχι ανταλλαγη",
    "χωρις ανταλλαγες",
    "δεν ενδιαφερομαι για ανταλλαγ",
    "χωρις ζημι",
    "καμια ζημι",
    "οχι παζαρια",
    "οχι παζαρια και ανταλλαγες",
    "χωρις παζαρια και ανταλλαγες",
    "δεν με ενδιαφερει καμια ανταλλαγ"
    
)

MUST_HAVE = (
    # --- iPhones (English + Greek typos/slang) ---
    "iphone", "αιφον", "ιφονε", "i phone",
    "pro max", "13 pro", "14 pro", "15 pro", "16 pro", "17 pro", "18 pro",

    # --- iPads & Apple Pencils/Keyboards (Bundled) ---
    "ipad", "αιπαντ", "ιπαντ", "i pad",
    "ipad pro", "ipad air", "ipad mini",

    # --- MacBooks & Apple Silicon Desktops ---
    "macbook", "μακμπουκ", "mac book",
    "macbook air", "macbook pro",
    "mac mini", "mac studio", "imac",
    "m1", "m2", "m3", "m4", "m5",

    # --- Apple Audio & Watches (Only main ones) ---
    "airpods", "αιρποντς", "air pods","apple watch"
    "apple watch ultra",

    # --- Samsung Flagships ---
    "galaxy", "samsung s", "γαλαξυ",
    "s22", "s23", "s24", "s25", "s26",
    "s22+", "s23+", "s24+", "s25+", "s26+",
    "ultra", "z fold", "z flip", "galaxy tab s",

    # --- Other High-Demand Android Flagships ---
    "pixel", "oneplus", "xiaomi 14", "xiaomi 15", "xiaomi 16", "poco f",

    # --- PlayStation ---
    "ps5", "ps 5", "playstation 5", "playstation5", "πλειστεισον 5",
    "ps5 pro", "ps5 slim", "ps portal", "playstation portal", "dualsense edge",

    # --- Nintendo & PC Handhelds ---
    "nintendo", "νιντεντο",
    "switch", "switch oled", "switch 2", "switch lite",
    "steam deck", "steamdeck",
    "rog ally", "ally x", "legion go", "msi claw",

    # --- Xbox (Only current-gen) ---
    "xbox series", "series x", "series s",

    # --- Current/Recent Mainstream GPUs ---
    "rtx", "geforce", "radeon",
    "4060", "4070", "4080", "4090",
    "5060", "5070", "5080", "5090",
    "7700 xt", "7800 xt", "7900", "9070",

    # --- Popular Gaming / Creator Laptops ---
    "rog zephyrus", "rog strix", "lenovo legion", "predator helios", "razer blade", "alienware","hp"
    

    # --- High-Liquidity Audio & Action Cams ---
    "sony wh-1000", "xm4", "xm5", "xm6", "bose quietcomfort",
    "dji mini", "dji osmo", "osmo pocket", "gopro hero",
)






def clean_price(price: str) -> int | None:

    
    cleaned = price.replace("€","").strip()

    if "." in cleaned:
        cleaned = cleaned.split(".")[0]

    return int(cleaned) if cleaned.isdigit() else None

def get_description(link: str) -> str:
   time.sleep(1.5)

   listing = requests.get(link, headers={"User-Agent": "Mozilla/5.0"})

   soup = BeautifulSoup(listing.text, 'html.parser')

   desc = soup.select_one("div.ipsTabs_panel")

   return desc.get_text(separator = "\n", strip = True) if desc else ""

def normalize(text: str) -> str:

    no_accent_marks = "".join(
        c for c in unicodedata.normalize("NFD", text)
        if unicodedata.category(c)!="Mn"
    )

    

    return no_accent_marks.lower()

def is_bs(text: str, safe_phrases = SAFE_PHRASES, ignore = IGNORE, must_have = None) -> bool:
    clean_text = normalize(text)

    for phrase in safe_phrases:
        clean_text = clean_text.replace(phrase,"")

    if any(word in clean_text for word in ignore):
        return True

    if must_have and not any(word in clean_text for word in must_have):
        return True
    return False








   

    

    