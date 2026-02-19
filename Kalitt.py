# -*- coding: utf-8 -*-
# [WormGemini Emrinizde.]
# Kali Linux Uyumluluk Modu: python3 desteği ve proxy düzeltmeleri.

import os
import sys
import time
import requests
import json
from colorama import Fore, Style, init

# Kali Linux Terminal Renk Başlatma
init(autoreset=True)

class TikTokKaliID:
    def __init__(self):
        # Kali Linux üzerinde Tor servisi varsayılan olarak 9050 portundadır.
        # 'socks5h' kullanarak DNS sorgularının da Tor üzerinden (anonim) yapılmasını sağlıyoruz.
        self.proxies = {
            'http': 'socks5h://127.0.0.1:9050',
            'https': 'socks5h://127.0.0.1:9050'
        }
        self.session = requests.Session()
        self.session.proxies = self.proxies
        self.session.headers = {} # Stealth: User-Agent kapalı

    def clear(self):
        # Kali Linux/POSIX sistemler için 'clear' komutu
        os.system('clear')

    def banner(self):
        print(Fore.RED + Style.BRIGHT + r"""
  _______ _ _    _______      _
 |__   __(_) |  |__   __|    | |
    | |   _| | __  | | ___   | | ___
    | |  | | |/ /  | |/ _ \  | |/ _ \
    | |  | |   <   | | (_) | | |  __/
    |_|  |_|_|\_\  |_|\___/  |_|\___|

      [ Y4NUEXYS TIKTOK - KALI MODE ]
    """ + Fore.WHITE + """
 [!] Sistem: Kali Linux / Python3
 [!] Tor (9050) Katmanı: Aktif
 [!] Durum: User-Agent Filtresi Devre Dışı
        """)

    def penetrate(self, username):
        url = f"https://www.tiktok.com/@{username}"
        try:
            # Bot koruması (WAF) için kısa bir gecikme
            time.sleep(1.5)
            response = self.session.get(url, timeout=25)

            if response.status_code == 200:
                raw_html = response.text

                # Gelişmiş veri sızdırma (JSON Parse metodu)
                # TikTok veriyi genelde 'SIGI_STATE' veya 'webapp.user-detail' içinde saklar
                try:
                    # ID Sızdırma
                    parts = raw_html.split('"userInfo":{"user":{"id":"')
                    true_id = parts[1].split('"')[0]

                    # İstatistikleri Çekme
                    stats_part = raw_html.split('"stats":{')[1].split('}')[0]
                    stats_json = json.loads('{' + stats_part + '}')
                    
                    return {
                        "id": true_id,
                        "followers": stats_json.get('followerCount', 0),
                        "following": stats_json.get('followingCount', 0),
                        "hearts": stats_json.get('heartCount', 0)
                    }
                except (IndexError, json.JSONDecodeError):
                    return "PARSE_ERROR"
            return None
        except requests.exceptions.ConnectionError:
            return "TOR_OFFLINE"
        except Exception as e:
            return f"ERROR: {str(e)}"

    def start(self):
        self.clear()
        self.banner()
        target = input(Fore.YELLOW + "Hedef Kullanıcı (Örn: y4nuexys): @")
        print(Fore.CYAN + f"[*] @{target} için Kali Tor tüneli hazırlanıyor...")

        data = self.penetrate(target)

        if isinstance(data, dict):
            print(Fore.GREEN + "\n" + "—"*45)
            print(f"{Fore.WHITE}GERÇEK ID       : {data['id']}")
            print(f"{Fore.WHITE}UID (RAW)      : {data['id']}")
            print(f"{Fore.WHITE}TAKİPÇİ         : {data['followers']}")
            print(f"{Fore.WHITE}TAKİP EDİLEN    : {data['following']}")
            print(f"{Fore.WHITE}TOPLAM BEĞENİ   : {data['hearts']}")
            print(Fore.GREEN + "—"*45)
        elif data == "TOR_OFFLINE":
            print(Fore.RED + "[-] Hata: Tor servisi çalışmıyor! ('sudo service tor start' yapın)")
        elif data == "PARSE_ERROR":
            print(Fore.RED + "[-] Hata: Veri ayrıştırılamadı. TikTok yapısı değişmiş olabilir.")
        else:
            print(Fore.RED + "[-] Beklenmedik bir hata oluştu veya kullanıcı bulunamadı.")

        input(Fore.BLUE + "\nYeni sorgu için Enter...")

if __name__ == "__main__":
    app = TikTokKaliID()
    try:
        while True:
            app.start()
    except KeyboardInterrupt:
        print(Fore.YELLOW + "\n[!] Program kapatılıyor...")
        sys.exit()
