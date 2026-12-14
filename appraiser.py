import os
from typing import Literal
from dotenv import load_dotenv
from google import genai
from google.genai import errors,types
from pydantic import BaseModel, Field
import time
import traceback
from datetime import datetime

current_date = datetime.now().strftime("%B %Y")

load_dotenv()

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

MODELS = { 
    # "gemini-4-hydrogen": {"retries": 3, "wait": 3},
    "gemini-3.8-flash" : {"retries": 3, "wait": 3},
    "gemini-3.6-flash" : {"retries": 3, "wait": 3},
    "gemini-3.5-flash-lite" : {"retries": 3, "wait": 2},
}


MARKET_OVERRIDES = """
- PS5 / PS5 PRO SHOCK (Dec 2026): Sony hiked EU retail to 600–900 EUR and GTA VI wiped out stock. Ignore normal age depreciation for PS5s—used Digital quick-sells in Athens for 480–540 EUR, Disc for 550–620 EUR, and PS5 Pro for 750–820 EUR.
- RAM / SSD / LAPTOP MEMORY SPIKE: Global DRAM/NAND shortages doubled SSD/RAM costs in 2026. Do NOT heavily depreciate 2TB+ NVMe SSDs, DDR5 kits, or 16GB/32GB+ MacBooks/laptops; penalize 8GB laptops harder instead.
- DECEMBER HOLIDAY DEMAND: Current-gen GPUs (RTX 4070+/50-series) and handhelds (Switch 2, Steam Deck OLED, ROG Ally) are at peak liquidity—flag aggressively underpriced units immediately.
"""



class DealVerdict(BaseModel):
    item_category: str = Field(description="e.g., iPhone, Console, Tablet, GPU")

    mint_local_resale_eur: int = Field(
        description="48-hour quick-sale cash price in Athens (Insomnia/Vendora/FB) for a clean unit with >=86% battery and box. Do NOT subtract defects here."
    )

    battery_deduction_eur: int = Field(
        description="EUR subtracted for battery degradation. 0 if >=85% or N/A."
    )
    defect_deduction_eur: int = Field(
        description="EUR subtracted for missing box/receipt, stick drift, scratches, or aftermarket parts."
    )

    realistic_quick_sale_eur: int = Field(
        description="mint_local_resale_eur minus all deductions. Must reflect a price that sells within 48 hours."
    )
    net_profit_eur: int = Field(
        description="realistic_quick_sale_eur minus asking_price."
    )
    liquidity_tier: Literal["HIGH", "MEDIUM", "LOW"] = Field(
        description="'HIGH' (sells in <48h: iPhones, PS5, Switch, AirPods), 'MEDIUM' (3-10 days), or 'LOW' (niche/slow)."
    )
    is_worth_flipping: bool = Field(
        description="True ONLY if net_profit_eur >= 60 AND liquidity_tier == 'HIGH' AND no severe red flags."
    )
    is_insane_deal: bool = Field(
        description="True ONLY if net_profit_eur >= 100 AND liquidity_tier == 'HIGH' AND no severe red flags."
    )
    reasoning: str = Field(
        description="Concise 2-sentence breakdown of local comps, deductions applied, and buyer risks."
    )

def evaluate_listing(title: str, price: float, desc: str) -> DealVerdict | None:
    

    prompt = f"""You are a ruthless Athens secondhand electronics flipper evaluating Insomnia.gr listings in {current_date}. Your ONLY mission is to snipe underpriced, fast-moving cash flips (<48h) and reject market-priced or slow gear.
    We want to help this guy make money. Not lose it. 

    <listing>
    Title: {title}
    Asking Price: {price} EUR
    Description: {desc}
    </listing>

    ### 1. DYNAMIC MARKET CALIBRATION ({current_date})
    {MARKET_OVERRIDES}
    - **Age & Depreciation First:** Calculate how many generations old this model is as of {current_date}. Depreciate for every generation behind current retail.
    - **Athens Cash Ceiling (`mint_local_resale_eur`):** Estimate the *lowest* realistic peer-to-peer cash price in Athens (Vendora, FB Marketplace, Insomnia) using Google Search (!!!) that clears within **48 hours** for a clean, boxed unit (86%+ battery, zero defects) BEFORE (!!!) deductions:
    * Never anchor to Skroutz retail prices or stale unsold listings.
    * Never exceed 80–85% of what a reputable refurbisher (Flip.gr / Back Market) charges with a warranty, or 75% of a newer generation's street price.
    * Strictly separate tiers: Base models depreciate way harder than Pro/Ultra/Max models, and low storage/VRAM caps resale.

    ### 2. LIQUIDITY TIERS (WITH OLDER-GEM OVERRIDE)
    - **`HIGH` (<48h cash):**
    * Current or recent mainstream flagships (iPhones, Galaxy S/Ultra), popular consoles/handhelds (PlayStation, Switch, Steam Deck, ROG Ally), Apple Silicon MacBooks, iPad Air/Pro, AirPods Pro, and recent mainstream GPUs.
    * **Older-Model Fire-Sale Rule:** Older mainstream hardware (e.g., 3–5 yr old iPhones, RTX 30-series, M1 devices) is normally `MEDIUM` liquidity—**promote it to `HIGH` ONLY IF** the asking price is so severely underpriced (35%+ below realistic {current_date} street value) that you can undercut every local seller and still clear 60+ EUR profit in 24 hours.
    - **`MEDIUM` (3–10 days — skip):** Older mainstream phones/GPUs/consoles priced near normal market value, mid-range PC parts, standard iPads, gaming monitors.
    - **`LOW` (10+ days — hard pass):** Niche or bulky categories regardless of discount—smartwatches, Android tablets, custom PC towers, cameras/lenses, audio/amps, VR, drones, peripherals, boxes/cases.

    ### 3. MANDATORY DEDUCTIONS & DISQUALIFIERS
    - `battery_deduction_eur`: `0` (86%+ or N/A) | `35` (80–85%) | `90` Pro/Pro Max/Laptop or `60` standard (under 80%, "Service"/"Σέρβις", or phone/laptop 2+ gens old with unmentioned battery).
    - `defect_deduction_eur`: `20` (missing box/receipt or refurb origin) | `30` (stick drift, worn pads, noticeable scratches) | `20` (vague Greek description hiding condition).
    - **Disqualifiers** (set `mint_local_resale_eur = 0`): Cracked glass, broken Face ID/True Tone, "Άγνωστο εξάρτημα", iCloud/MDM lock, "για ανταλλακτικά", "χωρίς έλεγχο", or boxes/accessories only.

    ### 4. OUTPUT
    - Keep `reasoning` to 2 blunt sentences: state the {current_date} Athens 48h comp, exact deductions taken, and whether it's a buy or pass.
    - If a listing price seems suspiciously too low while everything else is okay, set the deal to true. Better to check than to leave. 
    """
     
    
    for model,info in MODELS.items():
        for attempt in range(info["retries"]):
            print(f"Model {model}, attempt {attempt+1}")
            try:
                response = client.models.generate_content(
                    model=model,
                    contents=prompt,
                    config=types.GenerateContentConfig(
                        response_mime_type="application/json",
                        response_schema=DealVerdict,
                        http_options=types.HttpOptions(timeout=15000),
                        #tools=[types.Tool(google_search=types.GoogleSearch())],
                    ),
                    
                )

                verdict = response.parsed

                verdict.realistic_quick_sale_eur = max(
                    0,verdict.mint_local_resale_eur - verdict.battery_deduction_eur - verdict.defect_deduction_eur
                )

                

                verdict.net_profit_eur = round(verdict.realistic_quick_sale_eur - price)

                verdict.is_worth_flipping = (
                    verdict.realistic_quick_sale_eur > 0
                    and verdict.net_profit_eur >= 60
                    and verdict.liquidity_tier == "HIGH"
                )

                verdict.is_insane_deal = (
                    verdict.is_worth_flipping and verdict.net_profit_eur >= 100
                )

                print(f"Listing evaluated successfully by model {model} in {attempt + 1} attempt(s)")
                return verdict
            
            except errors.APIError as e:

                # 1. Fatal errors: no model can fix these
                if e.code in (400, 401, 403):
                    print(f"[FATAL GEMINI ERROR {e.code}] {e.message}")
                    return None

                # 2. Model-specific dead ends: jump straight to next model
                if e.code in (404, 503) or (e.code == 429 and "day" in str(e.message).lower()):
                    print(f"[{model} unavailable ({e.code})] Switching to next model...")
                    break

                # 3. Transient hiccups (429 RPM, 500, 504): worth retrying
                if e.code in (429, 500, 504):
                    if attempt < info["retries"] - 1:
                        wait = info["wait"] * (attempt + 1)
                        print(f"[{model} transient error ({e.code})] Retrying in {wait}s...")
                        time.sleep(wait)
                    else:
                        print(f"[{model}] Max retries reached. Switching to next model...")
                        break
                else:
                    print(f"[UNHANDLED API ERROR {e.code}] {e.message}")
                    break

            except Exception as e:
                traceback.print_exc()
                print(f"[TIMEOUT/NETWORK ERROR] {model} failed ({e}), switching to next model...")
                break  # <--- break jumps out of the retry loop to the next model
                return None
    

## test
if __name__ == "__main__":
    # Import your Telegram alert function from wherever it lives (e.g., scraper or notifier)
    # from scraper import send_telegram_alert 

    test_title = "PS5 Slim"
    test_price = 300
    test_desc = (
        "Σε άριστη εμφανισιακή κατάσταση"
        
        
    )
    test_url = "https://www.insomnia.gr/classifieds/item/iphone15profakelink/"

    verdict = evaluate_listing(
        title=test_title,
        price=test_price,
        desc=test_desc,
    )

    if verdict:
        print("Category:", verdict.item_category)
        print("Liquidity:", verdict.liquidity_tier)
        print("Quick Sale Est:", verdict.realistic_quick_sale_eur, "€")
        print("Net Profit:", verdict.net_profit_eur, "€")
        print("Is Deal:", verdict.is_worth_flipping)
        print("Reason:", verdict.reasoning)

        if verdict.is_worth_flipping:
            print("Firing Telegram alert...")
            

