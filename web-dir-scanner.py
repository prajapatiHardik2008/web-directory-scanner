import requests
import sys



def scan(url,wordlist):
    try:
        with open(wordlist,'r') as file:
            for line in file:
                directory = line.strip()
                fullurl = f"{url}/{directory}"
                try:
                    response = requests.get(fullurl,timeout=2)
                    if response.status_code == 200:
                        print(f"[+] Found: {fullurl} (HTTP 200)")
                    elif response.status_code == 403:
                        print(f"[-] Forbidden: {fullurl} (http 403)")
                    else:
                        pass
                except ConnectionError:
                    pass
    except FileExistsError:
        print(f"{wordlist} Not found [!]")
    except Exception as e:
        print(e)


if __name__ == "__main__":
    if len(sys.argv) <3:
        print("Usage : [*] python web-dir-scanner <url> <word_list> ")
    else:
        target = sys.argv[1]        
        wordlist = sys.argv[2]
        scan(target,wordlist)