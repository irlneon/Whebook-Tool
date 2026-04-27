import sys
import os
import asyncio
import httpx
from colorama import Fore, init

init(autoreset=True)

def clear():
    os.system('cls' if os.name == 'nt' else 'clear')

def set_title():
    if os.name == 'nt':
        os.system('title Criado por Neon :p')
    else:
        sys.stdout.write("\x1b]2;Criado por Neon :p\x07")
        sys.stdout.flush()

async def send_one(client, url, message, idx):
    try:
        resp = await client.post(url, json={"content": message})
        status = resp.status_code
        if status == 204:
            print(f"{Fore.GREEN}[ SUCESSO ]{Fore.WHITE} Mensagem {idx+1} enviada | Status: {Fore.GREEN}{status}")
        else:
            print(f"{Fore.RED}[ ERRO / RATE-LIMIT ]{Fore.WHITE} Mensagem {idx+1} | Status: {Fore.GREEN}{status}")
    except Exception as e:
        print(f"{Fore.RED}[ ERRO / CONEXÃO ]{Fore.WHITE} Mensagem {idx+1} | {Fore.RED}{e}")

async def spam(url, message, count, delay):
    async with httpx.AsyncClient(timeout=10) as client:
        if count == 0:
            i = 0
            while True:
                await send_one(client, url, message, i)
                i += 1
                await asyncio.sleep(delay)
        else:
            if delay == 0:
                tasks = [send_one(client, url, message, i) for i in range(count)]
                await asyncio.gather(*tasks)
            else:
                for i in range(count):
                    await send_one(client, url, message, i)
                    if i < count - 1:
                        await asyncio.sleep(delay)

def print_banner():
    banner = """
 ██╗    ██╗███████╗██████╗ ██╗  ██╗ ██████╗  ██████╗ ██╗  ██╗    ████████╗ ██████╗  ██████╗ ██╗     ███████╗
 ██║    ██║██╔════╝██╔══██╗██║  ██║██╔═══██╗██╔═══██╗██║ ██╔╝    ╚══██╔══╝██╔═══██╗██╔═══██╗██║     ██╔════╝
 ██║ █╗ ██║█████╗  ██████╔╝███████║██║   ██║██║   ██║█████╔╝        ██║   ██║   ██║██║   ██║██║     ███████╗
 ██║███╗██║██╔══╝  ██╔══██╗██╔══██║██║   ██║██║   ██║██╔═██╗        ██║   ██║   ██║██║   ██║██║     ╚════██║
 ╚███╔███╔╝███████╗██████╔╝██║  ██║╚██████╔╝╚██████╔╝██║  ██╗       ██║   ╚██████╔╝╚██████╔╝███████╗███████║
  ╚══╝╚══╝ ╚══════╝╚═════╝ ╚═╝  ╚═╝ ╚═════╝  ╚═════╝ ╚═╝  ╚═╝       ╚═╝    ╚═════╝  ╚═════╝ ╚══════╝╚══════╝
                                                                                                           
                                                 github.com/irlneon
"""
    print(Fore.BLUE + banner)

def show_menu():
    print(f"{Fore.BLUE}[ 1 ]{Fore.WHITE} Webhook Spammer")
    print(f"{Fore.BLUE}[ 2 ]{Fore.WHITE} Credits")
    print(f"{Fore.BLUE}[ 3 ]{Fore.WHITE} Exit")

def prompt_input(text):
    print(f"{Fore.BLUE}> {Fore.WHITE}{text}", end='')
    return input()

async def main():
    set_title()
    while True:
        clear()
        print_banner()
        show_menu()
        print()
        choice = prompt_input("Choose an option: ")

        if choice == '1':
            url = prompt_input("URL do Webhook: ")
            message = prompt_input("Mensagem: ")
            count_str = prompt_input("Quantidade de mensagens (0 para infinito): ")
            try:
                count = int(count_str)
                if count < 0:
                    raise ValueError
            except:
                print(Fore.RED + "Quantidade inválida.")
                await asyncio.sleep(1)
                continue
            delay_str = prompt_input("Delay (segundos): ")
            try:
                delay = float(delay_str)
                if delay < 0:
                    raise ValueError
            except:
                print(Fore.RED + "Delay inválido.")
                await asyncio.sleep(1)
                continue

            clear()
            print(Fore.WHITE + "Iniciando spam...\n")
            try:
                await spam(url, message, count, delay)
            except KeyboardInterrupt:
                print(Fore.YELLOW + "\nSpam interrompido.")
            print(Fore.WHITE + "\nSpam concluído. Retornando ao menu...\n")
            await asyncio.sleep(2)

        elif choice == '2':
            clear()
            print(Fore.WHITE + "Developed by Neon | GitHub: irlneon\n")
            input(Fore.WHITE + "Press Enter to return...")

        elif choice == '3':
            clear()
            sys.exit(0)

        else:
            print(Fore.RED + "Opção inválida.")
            await asyncio.sleep(1)

if __name__ == "__main__":
    asyncio.run(main())