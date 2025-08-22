import requests
import json
import random
import time
from eth_account import Account
import bech32

def load_proxies(filename="proxy.txt"):
    with open(filename, "r") as f:
        return [line.strip() for line in f if line.strip()]

proxies_list = load_proxies()

def get_random_proxy():
    proxy = random.choice(proxies_list)
    return {
        "http": proxy,
        "https": proxy,
    }

def evm_to_injective(evm_address):
    if evm_address.startswith("0x"):
        evm_address = evm_address[2:]
    address_bytes = bytes.fromhex(evm_address)
    five_bit_r = bech32.convertbits(address_bytes, 8, 5)
    return bech32.bech32_encode("inj", five_bit_r)

def claim_injective_faucet(inj_address):
    url = "https://d1ikjbl0xk5pmx.cloudfront.net/v2/faucet"

    headers = {
        "authority": "jsbqfdd4yk.execute-api.us-east-1.amazonaws.com",
        "accept": "application/json, text/plain, */*",
        "accept-encoding": "gzip, deflate, br, zstd",
        "accept-language": "en-US,en;q=0.9",
        "content-type": "application/json",
        "origin": "https://multivm.injective.com",
        "referer": "https://multivm.injective.com/",
        "user-agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/138.0.0.0 Safari/537.36"
    }

    payload = {"address": inj_address}
    proxy = get_random_proxy()

    try:
        response = requests.post(url, headers=headers, json=payload, proxies=proxy, timeout=15)
        return response.text
    except Exception as e:
        return f"Proxy error: {e}"

def main():
    with open("address.txt", "r") as f:
        evm_addresses = [line.strip() for line in f if line.strip()]

    for evm in evm_addresses:
        inj_address = evm_to_injective(evm)
        print(f"[+] Claiming for {evm} as {inj_address} ...")

        result = claim_injective_faucet(inj_address)
        print("[✓] Response:", result)

        time.sleep(random.randint(5, 12))

if __name__ == "__main__":
    main()
