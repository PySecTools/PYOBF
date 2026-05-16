import os
import re
import random
import base64
from colorama import init, Fore, Style

init(autoreset=True)

BANNER = f"""
                                                        {Fore.LIGHTRED_EX}██████╗ ██╗   ██╗{Fore.LIGHTYELLOW_EX}     ██████╗ ██████╗ ███████╗
                                                        {Fore.LIGHTRED_EX}██╔══██╗╚██╗ ██╔╝{Fore.LIGHTYELLOW_EX}    ██╔═══██╗██╔══██╗██╔════╝
                                                        {Fore.LIGHTRED_EX}██████╔╝ ╚████╔╝ {Fore.LIGHTYELLOW_EX}    ██║   ██║██████╔╝█████╗  
                                                        {Fore.LIGHTRED_EX}██╔═══╝   ╚██╔╝  {Fore.LIGHTYELLOW_EX}    ██║   ██║██╔══██╗██╔══╝  
                                                        {Fore.LIGHTRED_EX}██║        ██║   {Fore.LIGHTYELLOW_EX}    ╚██████╔╝██████╔╝██║     
                                                        {Fore.LIGHTRED_EX}╚═╝        ╚═╝   {Fore.LIGHTYELLOW_EX}     ╚═════╝ ╚═════╝ ╚═╝     
                                                        
                                                                                
                                                                {Fore.LIGHTGREEN_EX}Python Obfuscator Tool v2.0{Fore.CYAN}
                                    
"""

class Obfuscator:
    def __init__(self, input_path, output_path=None):
        self.input_path = input_path
        self.output_path = output_path or input_path.replace('.py', '_obf.py')
        self.key = random.randint(1, 255)
        self.code = ""
        
    def load(self):
        with open(self.input_path, 'r', encoding='utf-8') as f:
            self.code = f.read()
        return self
    
    def remove_comments(self):
        lines = self.code.split('\n')
        clean = []
        for line in lines:
            in_str = False
            str_char = None
            pos = -1
            i = 0
            while i < len(line):
                c = line[i]
                if c in ['"', "'"] and not in_str:
                    in_str = True
                    str_char = c
                elif c == str_char and in_str:
                    in_str = False
                    str_char = None
                elif c == '#' and not in_str:
                    pos = i
                    break
                i += 1
            if pos != -1:
                line = line[:pos]
            clean.append(line)
        self.code = '\n'.join(clean)
        return self
    
    def rename_vars(self):
        vars_found = re.compile(r'^([a-zA-Z_][a-zA-Z0-9_]*)\s*=', re.MULTILINE).findall(self.code)
        kw = {'def', 'if', 'else', 'for', 'while', 'return', 'import', 'from', 
              'as', 'in', 'is', 'not', 'and', 'or', 'True', 'False', 'None',
              'class', 'try', 'except', 'finally', 'with', 'lambda', 'yield'}
        
        vars_found = [v for v in vars_found if v not in kw and len(v) > 1]
        names = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 
                 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z']
        
        repl = {}
        for idx, var in enumerate(set(vars_found)):
            if idx < len(names):
                repl[var] = names[idx]
        
        for old, new in repl.items():
            self.code = re.sub(rf'\b{old}\b', new, self.code)
        return self
    
    def compress(self):
        lines = self.code.split('\n')
        compact = []
        for line in lines:
            line = re.sub(r'\s*=\s*', '=', line)
            line = re.sub(r'\s*\+\s*', '+', line)
            line = re.sub(r'\s*,\s*', ',', line)
            line = re.sub(r'\s*:\s*', ':', line)
            line = re.sub(r'\s*\(\s*', '(', line)
            line = re.sub(r'\s*\)\s*', ')', line)
            line = re.sub(r'\s+$', '', line)
            if line.strip() or line == '':
                compact.append(line)
        self.code = '\n'.join(compact)
        return self
    
    def encrypt(self):
        xored = [ord(c) ^ self.key for c in self.code]
        xored_str = ''.join(chr(b) for b in xored)
        encoded = base64.b64encode(xored_str.encode('utf-8')).decode('utf-8')
        
        v = [''.join(random.choices('abcdefghijklmnopqrstuvwxyz', k=random.randint(4, 8))) for _ in range(5)]
        
        self.code = f'''import base64
{v[0]}={self.key}
{v[1]}="{encoded}"
{v[2]}=base64.b64decode({v[1]}).decode('utf-8')
{v[3]}=[ord(c)for c in {v[2]}]
{v[4]}=''.join(chr(n^{v[0]})for n in {v[3]})
exec({v[4]})
'''
        return self
    
    def save(self):
        with open(self.output_path, 'w', encoding='utf-8') as f:
            f.write(self.code)
        return self
    
    def run(self):
        self.load().remove_comments().rename_vars().compress().encrypt().save()
        
        orig_size = len(open(self.input_path, 'r', encoding='utf-8').read())
        new_size = len(self.code)
        
        print(f"\n{Fore.GREEN}[✓] {Style.BRIGHT}Successfully obfuscated!")
        print(f"{Fore.YELLOW}[+] Input:  {self.input_path}")
        print(f"{Fore.YELLOW}[+] Output: {self.output_path}")
        print(f"{Fore.YELLOW}[+] XOR Key: {self.key}")
        print(f"{Fore.YELLOW}[+] Size:    {orig_size} → {new_size} bytes ({(new_size/orig_size)*100:.1f}%)")
        return self


def main():
    os.system('clear' if os.name == 'posix' else 'cls')
    print(BANNER)
    
    while True:
        print(f"\n{Fore.CYAN}[{Fore.LIGHTGREEN_EX}1{Fore.CYAN}] {Fore.WHITE}Obfuscate file")
        print(f"{Fore.CYAN}[{Fore.LIGHTRED_EX}0{Fore.CYAN}] {Fore.LIGHTRED_EX}Exit")
        
        choice = input(f"\n{Fore.YELLOW}[>] {Fore.CYAN}Choose: {Fore.WHITE}").strip()
        
        if choice == '0':
            print(f"\n{Fore.LIGHTGREEN_EX}[!] Goodbye!{Style.RESET_ALL}")
            break
        elif choice == '1':
            path = input(f"{Fore.YELLOW}[>] {Fore.CYAN}File path: {Fore.WHITE}").strip()
            
            if not os.path.exists(path):
                print(f"{Fore.RED}[✗] File not found!")
                continue
            
            if not path.endswith('.py'):
                print(f"{Fore.RED}[✗] Please provide a .py file!")
                continue
            
            print(f"\n{Fore.CYAN}[*] Processing...{Style.RESET_ALL}")
            try:
                obf = Obfuscator(path)
                obf.run()
            except Exception as e:
                print(f"{Fore.RED}[✗] Error: {e}")
        else:
            print(f"{Fore.RED}[✗] Invalid choice!")


if __name__ == "__main__":
    main()
