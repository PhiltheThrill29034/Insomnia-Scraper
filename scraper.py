import requests
from bs4 import BeautifulSoup
from utils import *
from appraiser import *
from notifier import *
from database import *
import random



init_db()

save = True
session = requests.Session()
session.headers.update({
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36"
})

consecutive_errors = 0
try:
    while True:
        try: 

            url = "https://www.insomnia.gr/classifieds/"

            

            for page in range(3):

                print("Page Number: ", page + 1, "\n")

                curr_page = session.get(url,timeout=(5,15))
                curr_page.raise_for_status()
                consecutive_errors = 0

                soup = BeautifulSoup(curr_page.text, 'html.parser')
                cards = soup.select("article.insAdvert")
                print("Cards found:", len(cards), "\n")
                
                
                for card in cards:
                    
                    price_tag = card.select_one("span.cFilePrice")
                    title_tag = card.select_one("h4 a")
                    

                    if price_tag and title_tag:
                        
                        price = price_tag.get_text(strip=True)
                        title = title_tag.get_text(strip=True)

                        link = title_tag["href"]

                        print("Title: ", title)
                        print("Price: ", price)
                        print("Listing link: ", link)

                        if listing_exists(link):
                            print(f"Listing {title} already in DB!! Continuing")
                            continue

                        price_int = clean_price(price)

                        if not price_int or not (5 <= price_int <= 500):
                            print("[IGNORE] Bad price\n")
                            continue

                        if is_bs(title, must_have=MUST_HAVE): # check if title contains banned words
                            print("[IGNORE] Title doesn't meet requirements\n")
                            continue

                        desc = get_description(link)

                        if is_bs(desc):
                            print("[IGNORE] Description doesn't meet requirements\n")
                            continue

                        verdict = evaluate_listing(title, price_int, desc)
                        time.sleep(4) # 3 seconds between evaluations to not run out of free uses

                        
                        
                        if verdict:
                            
                            if verdict.is_insane_deal:
                                alert = (
                                    f"🔥 INSANE DEAL FOUND: {title}\n"
                                    f"💰 Asking: {price_int}€ (Est. Value: ~{verdict.realistic_quick_sale_eur}€)\n"
                                    f"🧠 Why: {verdict.reasoning}\n"
                                    f"🔗 {link}"
                                )
                                send_telegram(alert)
                            
                            elif verdict.is_worth_flipping:
                                alert = (
                                    f"🔥 DEAL FOUND: {title}\n"
                                    f"💰 Asking: {price_int}€ (Est. Value: ~{verdict.realistic_quick_sale_eur}€)\n"
                                    f"🧠 Why: {verdict.reasoning}\n"
                                    f"🔗 {link}"
                                )
                                send_telegram(alert)
                            else: 
                                print("Not a deal")
                                print(f"Reason: {verdict.reasoning}")

                            

                            if save: 
                                save_listing(link, title, price_int, desc, verdict.is_worth_flipping, verdict.is_insane_deal, verdict.realistic_quick_sale_eur)
                    

                            
                print("END OF PAGE ", page + 1)


                if page >= 2:
                    break

                next_button = soup.select_one('nav.ipsPaginationNav a[rel="next"]')

                if not next_button:
                    break

                url = next_button["href"]
                print("Link to next page: ", url, "\n")
                time.sleep(random.uniform(2, 4))

                
        except requests.exceptions.RequestException:
            consecutive_errors += 1
            print(f"[NETWORK ERROR] {consecutive_errors} errors, waiting 60s until next request...")
            time.sleep(60)
            continue

            
        time.sleep(random.uniform(270, 330))

except Exception as e:
    print(f"ERROR: {e}")
    msg = ("UNEXPECTED SCRIPT TERMINATION\n"
           f"Reason: {e}")
    send_telegram(msg)




            


                