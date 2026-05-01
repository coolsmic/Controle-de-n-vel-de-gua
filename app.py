## entrada
niveis_agua = [1, 2, 3, 4, 5]

## biblioteca
import colorama
from colorama import Fore, Style

## processamento
def cores_msg(nivel):
    if nivel_atual == 1:
        return colorama.Fore.GREEN + "Situação crítica, nível de água muito baixo."
    elif nivel_atual == 2:
        return colorama.Fore.YELLOW + "Nível de água baixo."
    elif nivel_atual == 3:
        return colorama.Fore.YELLOW + "Nível de água médio."
    elif nivel_atual == 4:
        return colorama.Fore.RED + "Nível crítico, nível alto de água."
    elif nivel_atual == 5:
        return colorama.Fore.RED + "Nível de emergência, nível muito alto de água."
    else:
        return "Nível inválido. Por favor, digite um número entre 1 e 5."
 

nivel_atual = int(input("Digite o nível de água (1 a 5): "))

mensagem = cores_msg(nivel_atual)


## saída
if nivel_atual in niveis_agua:
 cor, mensagem = cores_msg(nivel_atual), mensagem
 print(cor + mensagem)

print(Style.RESET_ALL) 
