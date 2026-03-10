print("Digite a quantidade de vendas de 2022:  ")
vendas_2022 = int(input())
print("Digite a quantidade de vendas de 2023:  ")
vendas_2023 = int(input())
variação = (vendas_2023 - vendas_2022) / vendas_2022 * 100
if variação > 20:
    print("Bonificação para o time de vendas")

if variação < 20 and variação > 2:
    print("pequena bonificação para time de vendas")

if variação < 2 and variação > -10:
    print("planejamento de políticas de incentivo às vendas")

if variação < -10:
    print("corte de gastos")