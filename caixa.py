cor = {"verde":"\033[1;32m",
       "branco":"\033[1m",
       "vermelho":"\033[1;31m",
       "n":"\033[m"
       }

total = 0

while True:
   confirmacao = ' '
   while confirmacao not in ("s","n"):
      confirmacao = str(input("\nDeseja fazer uma operação? [S/N] ")).lower().strip()
   if confirmacao == "n":
      break
   
   print(f"""{cor['branco']}{"="*25}
[1] Entrada de Dinheiro
[2] Retirada de Dinheiro
[3] Total em caixa
[4] Sair{cor['n']}""")
   opcao = 0
   while opcao not in (1, 2, 3, 4):
      opcao = int(input("\nFaça sua escolha: "))
   if opcao == 1:
      quantia = float(input(f"Informe o valor da {cor['verde']}ENTRADA{cor['n']}: "))
      total += quantia
   
   if opcao == 2:
      quantia = float(input(f"Informe o valor da {cor['vermelho']}RETIRADA{cor['n']}: "))
      total -= quantia

   if opcao == 3:
      if total >= 0:
         print(f"O total é de {cor['verde']}R${total:.2f}{cor['n']}")
      else:
         print(f"O total é de {cor['vermelho']}R${total:.2f}{cor['n']}")
   
   if opcao == 4:
      break

print("Operação finalizada.")
if total < 0:
   print(f"O total em caixa foi de: {cor['vermelho']}R${total:.2f}{cor['n']}")
else:
   print(f"O total em caixa foi de: {cor['verde']}R${total:.2f}{cor['n']}")
   
