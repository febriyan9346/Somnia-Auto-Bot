import os
import requests
import json
from eth_account import Account
from eth_account.messages import encode_defunct
import time
from datetime import datetime, timedelta
import pytz
from colorama import Fore, Back, Style, init
import random

os.system('clear' if os.name == 'posix' else 'cls')

import warnings
warnings.filterwarnings('ignore')

import sys
if not sys.warnoptions:
    os.environ["PYTHONWARNINGS"] = "ignore"

init(autoreset=True)

WIB = pytz.timezone('Asia/Jakarta')

class SomniaBot:
    def __init__(self):
        self.base_url = "https://quest.somnia.network/api"
        self.headers = {
            "accept": "application/json",
            "accept-encoding": "gzip, deflate, br, zstd",
            "accept-language": "en-US,en;q=0.9",
            "cache-control": "no-cache",
            "content-type": "application/json",
            "origin": "https://quest.somnia.network",
            "referer": "https://quest.somnia.network/",
            "sec-ch-ua": '"Chromium";v="142", "Google Chrome";v="142", "Not_A Brand";v="99"',
            "sec-ch-ua-mobile": "?0",
            "sec-ch-ua-platform": '"Windows"',
            "sec-fetch-dest": "empty",
            "sec-fetch-mode": "cors",
            "sec-fetch-site": "same-origin",
            "user-agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/142.0.0.0 Safari/537.36"
        }
        self.proxies = []
        self.current_proxy_index = 0
        self.use_proxy = False
        
    def get_wib_time(self):
        return datetime.now(WIB).strftime('%H:%M:%S')
    
    def print_banner(self):
        banner = f"""
{Fore.CYAN}SOMNIA AUTO BOT{Style.RESET_ALL}
{Fore.WHITE}By: FEBRIYAN{Style.RESET_ALL}
{Fore.CYAN}============================================================{Style.RESET_ALL}
"""
        print(banner)
    
    def log(self, message, level="INFO"):
        time_str = self.get_wib_time()
        
        if level == "INFO":
            color = Fore.CYAN
            symbol = "[INFO]"
        elif level == "SUCCESS":
            color = Fore.GREEN
            symbol = "[SUCCESS]"
        elif level == "ERROR":
            color = Fore.RED
            symbol = "[ERROR]"
        elif level == "WARNING":
            color = Fore.YELLOW
            symbol = "[WARNING]"
        elif level == "CYCLE":
            color = Fore.MAGENTA
            symbol = "[CYCLE]"
        else:
            color = Fore.WHITE
            symbol = "[LOG]"
        
        print(f"[{time_str}] {color}{symbol} {message}{Style.RESET_ALL}")
    
    def show_menu(self):
        print(f"{Fore.CYAN}============================================================{Style.RESET_ALL}")
        print(f"{Fore.CYAN}Select Mode:{Style.RESET_ALL}")
        print(f"{Fore.GREEN}1. Run with proxy")
        print(f"2. Run without proxy{Style.RESET_ALL}")
        print(f"{Fore.CYAN}============================================================{Style.RESET_ALL}")
        
        while True:
            try:
                choice = input(f"{Fore.GREEN}Enter your choice (1/2): {Style.RESET_ALL}").strip()
                if choice in ['1', '2']:
                    return choice
                else:
                    print(f"{Fore.RED}Invalid choice! Please enter 1 or 2.{Style.RESET_ALL}")
            except KeyboardInterrupt:
                print(f"\n{Fore.RED}Program terminated by user.{Style.RESET_ALL}")
                exit(0)
    
    def load_proxies(self, filename="proxy.txt"):
        try:
            with open(filename, 'r') as f:
                proxies = [line.strip() for line in f if line.strip()]
            
            if proxies:
                self.log(f"Loaded {len(proxies)} proxies from {filename}", "SUCCESS")
                self.proxies = proxies
            else:
                self.log(f"No proxies found in {filename}", "WARNING")
            return proxies
            
        except FileNotFoundError:
            self.log(f"File {filename} not found", "WARNING")
            return []
        except Exception as e:
            self.log(f"Error loading proxies: {e}", "ERROR")
            return []
    
    def get_next_proxy(self):
        if not self.proxies or not self.use_proxy:
            return None
        
        proxy = self.proxies[self.current_proxy_index]
        self.current_proxy_index = (self.current_proxy_index + 1) % len(self.proxies)
        
        if proxy.startswith('http://') or proxy.startswith('https://'):
            return {
                'http': proxy,
                'https': proxy
            }
        else:
            return {
                'http': f'http://{proxy}',
                'https': f'http://{proxy}'
            }
    
    def sign_message(self, private_key, wallet_address):
        try:
            message = '{"onboardingUrl":"https://quest.somnia.network"}'
            
            encoded_msg = encode_defunct(text=message)
            account = Account.from_key(private_key)
            signed_message = account.sign_message(encoded_msg)
            
            signature = signed_message.signature.hex()
            if not signature.startswith('0x'):
                signature = '0x' + signature
                
            return signature
        except Exception as e:
            self.log(f"Error signing message: {e}", "ERROR")
            return None
    
    def login(self, private_key, proxy=None):
        try:
            account = Account.from_key(private_key)
            wallet_address = account.address
            
            short_wallet = f"{wallet_address[:6]}...{wallet_address[-4:]}"
            self.log(f"Wallet: {short_wallet}", "INFO")
            
            signature = self.sign_message(private_key, wallet_address)
            
            if not signature:
                self.log("Failed to generate signature", "ERROR")
                return None
            
            payload = {
                "walletAddress": wallet_address,
                "signature": signature
            }
            
            response = requests.post(
                f"{self.base_url}/auth/onboard",
                headers=self.headers,
                json=payload,
                proxies=proxy,
                timeout=30
            )
            
            if response.status_code == 200 or response.status_code == 201:
                data = response.json()
                token = data.get('token')
                
                if token:
                    self.log("Login successful!", "SUCCESS")
                    is_sub = data.get('isSubAccount', False)
                    if is_sub:
                        parent = data.get('parentAddress')
                        self.log(f"Sub Account | Parent: {parent[:6]}...{parent[-4:]}", "INFO")
                    return token
                else:
                    self.log("Token not found in response", "ERROR")
                    return None
            else:
                self.log(f"Login failed: {response.status_code}", "ERROR")
                return None
                
        except Exception as e:
            self.log(f"Login error: {e}", "ERROR")
            return None
    
    def get_stats(self, token, proxy=None):
        try:
            stats_headers = self.headers.copy()
            stats_headers["authorization"] = f"Bearer {token}"
            
            response = requests.get(
                f"{self.base_url}/stats",
                headers=stats_headers,
                proxies=proxy,
                timeout=30
            )
            
            if response.status_code == 200:
                data = response.json()
                self.log("Stats Retrieved!", "SUCCESS")
                
                stats_msg = (f"Rank: {data.get('rank', 'N/A')} | "
                           f"Points: {data.get('totalPoints', 'N/A')} | "
                           f"Final Points: {data.get('finalPoints', 'N/A')}")
                self.log(stats_msg, "INFO")
                
                stats_msg2 = (f"Streak: {data.get('streakCount', 'N/A')} days | "
                            f"Booster: {data.get('dailyBooster', 'N/A')}x | "
                            f"Quests: {data.get('questsCompleted', 'N/A')}")
                self.log(stats_msg2, "INFO")
                
                return data
            else:
                self.log(f"Failed to get stats: {response.status_code}", "ERROR")
                return None
                
        except Exception as e:
            self.log(f"Stats error: {e}", "ERROR")
            return None
    
    def daily_gm(self, token, proxy=None):
        try:
            self.log("Processing Daily GM Check-in...", "INFO")
            
            gm_headers = self.headers.copy()
            gm_headers["authorization"] = f"Bearer {token}"
            
            response = requests.post(
                f"{self.base_url}/users/gm",
                headers=gm_headers,
                proxies=proxy,
                timeout=30
            )
            
            if response.status_code == 200 or response.status_code == 201:
                data = response.json()
                self.log("GM Check-in Success!", "SUCCESS")
                
                reward_msg = (f"Booster: {data.get('dailyBooster', 'N/A')}x | "
                            f"Points: {data.get('totalPoints', 'N/A')} | "
                            f"Streak: {data.get('streakCount', 'N/A')} days")
                self.log(reward_msg, "SUCCESS")
                
                return True
            else:
                self.log(f"GM check-in failed: {response.status_code}", "ERROR")
                return False
                
        except Exception as e:
            self.log(f"GM error: {e}", "ERROR")
            return False
    
    def random_delay(self, min_sec=1, max_sec=3):
        delay = random.randint(min_sec, max_sec)
        time.sleep(delay)
    
    def process_account(self, private_key, account_num, total_accounts):
        self.log(f"Account #{account_num}/{total_accounts}", "INFO")
        
        proxy = self.get_next_proxy()
        if proxy:
            proxy_display = list(proxy.values())[0]
            self.log(f"Proxy: {proxy_display}", "INFO")
        else:
            self.log("Proxy: No Proxy", "INFO")
        
        token = self.login(private_key, proxy)
        
        if not token:
            self.log("Skipping this account due to login failure", "ERROR")
            return False
        
        self.random_delay(2, 4)
        
        self.get_stats(token, proxy)
        
        self.random_delay(2, 4)
        
        success = self.daily_gm(token, proxy)
        
        return success
    
    def load_accounts(self, filename="accounts.txt"):
        try:
            with open(filename, 'r') as f:
                accounts = [line.strip() for line in f if line.strip()]
            
            self.log(f"Loaded {len(accounts)} accounts successfully", "SUCCESS")
            return accounts
            
        except FileNotFoundError:
            self.log(f"File {filename} not found!", "ERROR")
            self.log(f"Please create {filename} and add your private keys", "WARNING")
            return []
        except Exception as e:
            self.log(f"Error loading accounts: {e}", "ERROR")
            return []
    
    def countdown(self, seconds):
        for i in range(seconds, 0, -1):
            hours = i // 3600
            minutes = (i % 3600) // 60
            secs = i % 60
            print(f"\r[COUNTDOWN] Next cycle in: {hours:02d}:{minutes:02d}:{secs:02d} ", end="", flush=True)
            time.sleep(1)
        print("\r" + " " * 60 + "\r", end="", flush=True)
    
    def run_once(self):
        accounts = self.load_accounts()
        
        if not accounts:
            return False
        
        print(f"\n{Fore.CYAN}============================================================{Style.RESET_ALL}\n")
        
        success_count = 0
        total_accounts = len(accounts)
        
        for idx, private_key in enumerate(accounts, 1):
            if self.process_account(private_key, idx, total_accounts):
                success_count += 1
            
            if idx < total_accounts:
                print(f"{Fore.WHITE}............................................................{Style.RESET_ALL}")
                time.sleep(3)
        
        return success_count, total_accounts
    
    def run(self):
        self.print_banner()
        
        choice = self.show_menu()
        
        if choice == '1':
            self.use_proxy = True
            self.load_proxies()
            self.log("Running with proxy", "INFO")
        else:
            self.use_proxy = False
            self.log("Running without proxy", "INFO")
        
        print(f"\n{Fore.CYAN}============================================================{Style.RESET_ALL}\n")
        
        cycle = 1
        
        while True:
            try:
                self.log(f"Cycle #{cycle} Started", "CYCLE")
                print(f"{Fore.CYAN}------------------------------------------------------------{Style.RESET_ALL}")
                
                result = self.run_once()
                
                if not result:
                    self.log("No accounts to process. Exiting...", "ERROR")
                    break
                
                success_count, total_accounts = result
                
                print(f"{Fore.CYAN}------------------------------------------------------------{Style.RESET_ALL}")
                self.log(f"Cycle #{cycle} Complete | Success: {success_count}/{total_accounts}", "CYCLE")
                print(f"{Fore.CYAN}============================================================{Style.RESET_ALL}\n")
                
                cycle += 1
                
                wait_time = 24 * 3600
                self.countdown(wait_time)
                
            except KeyboardInterrupt:
                self.log("Bot stopped by user", "WARNING")
                break
            except Exception as e:
                self.log(f"Unexpected error: {e}", "ERROR")
                self.log("Retrying in 5 minutes...", "WARNING")
                time.sleep(300)

if __name__ == "__main__":
    try:
        bot = SomniaBot()
        bot.run()
    except KeyboardInterrupt:
        print(f"\n{Fore.RED}Program terminated by user.{Style.RESET_ALL}")
    except Exception as e:
        print(f"{Fore.RED}Unexpected error: {e}{Style.RESET_ALL}")
