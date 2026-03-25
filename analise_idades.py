from collections import Counter

def separador(char="─", largura=55):
    print(char * largura)

def coletar_idades():
    print()
    separador("═")
    print("       ANÁLISE ESTATÍSTICA DE IDADES")
    separador("═")
    print("  Digite as idades uma a uma.")
    print("  Pressione ENTER em branco para finalizar.")
    separador()

    idades = []
    while True:
        entrada = input(f"  Idade {len(idades)+1}: ").strip()
        if entrada == "":
            if len(idades) == 0:
                print("  ⚠  Informe ao menos uma idade!")
                continue
            break
        try:
            idade = int(entrada)
            if idade < 0 or idade > 150:
                print("  ⚠  Idade inválida. Digite um valor entre 0 e 150.")
                continue
            idades.append(idade)
        except ValueError:
            print("  ⚠  Digite apenas números inteiros.")

    return idades

def exibir_rol(idades):
    rol = sorted(idades)
    separador("═")
    print("  ROL (idades em ordem crescente)")
    separador()
    linha = "  " + ", ".join(str(i) for i in rol)
    # Quebra de linha se muito longo
    if len(linha) > 53:
        partes = []
        linha_atual = "  "
        for idx, val in enumerate(rol):
            token = str(val) + (", " if idx < len(rol)-1 else "")
            if len(linha_atual) + len(token) > 53:
                partes.append(linha_atual.rstrip(", "))
                linha_atual = "  " + token
            else:
                linha_atual += token
        partes.append(linha_atual.rstrip(", "))
        for p in partes:
            print(p)
    else:
        print(linha)
    print(f"\n  Total de idades informadas: {len(idades)}")
    return rol

def exibir_frequencias(rol):
    n = len(rol)
    contagem = Counter(rol)
    valores = sorted(contagem.keys())

    # --- Frequência Absoluta ---
    separador("═")
    print("  FREQUÊNCIA ABSOLUTA")
    separador()
    print(f"  {'Idade':>6}  {'Freq (fi)':>10}")
    separador("─", 25)
    for v in valores:
        print(f"  {v:>6}  {contagem[v]:>10}")
    separador("─", 25)
    print(f"  {'Total':>6}  {n:>10}")

    # --- Frequência Acumulada ---
    separador("═")
    print("  FREQUÊNCIA ACUMULADA")
    separador()
    print(f"  {'Idade':>6}  {'Freq (fi)':>10}  {'Ac. (Fi)':>10}")
    separador("─", 35)
    acumulada = 0
    for v in valores:
        acumulada += contagem[v]
        print(f"  {v:>6}  {contagem[v]:>10}  {acumulada:>10}")
    separador("─", 35)
    print(f"  {'Total':>6}  {n:>10}  {n:>10}")

    # --- Frequência Relativa ---
    separador("═")
    print("  FREQUÊNCIA RELATIVA (fr = fi / n)")
    separador()
    print(f"  {'Idade':>6}  {'Freq (fi)':>10}  {'Rel. (fr)':>10}  {'fr (%)':>8}")
    separador("─", 45)
    soma_rel = 0.0
    for v in valores:
        fr = contagem[v] / n
        soma_rel += fr
        print(f"  {v:>6}  {contagem[v]:>10}  {fr:>10.4f}  {fr*100:>7.2f}%")
    separador("─", 45)
    print(f"  {'Total':>6}  {n:>10}  {soma_rel:>10.4f}  {soma_rel*100:>7.2f}%")

    # --- Frequência Relativa Acumulada ---
    separador("═")
    print("  FREQUÊNCIA RELATIVA ACUMULADA (Fr = Fi / n)")
    separador()
    print(f"  {'Idade':>6}  {'Rel. (fr)':>10}  {'Ac. (Fr)':>10}  {'Fr (%)':>8}")
    separador("─", 45)
    acum_rel = 0.0
    for v in valores:
        fr = contagem[v] / n
        acum_rel += fr
        print(f"  {v:>6}  {fr:>10.4f}  {acum_rel:>10.4f}  {acum_rel*100:>7.2f}%")
    separador("─", 45)
    print(f"  {'Total':>6}  {1.0:>10.4f}  {1.0:>10.4f}  {100.0:>7.2f}%")

    separador("═")
    print("  Análise concluída!")
    separador("═")
    print()

def main():
    idades = coletar_idades()
    rol = exibir_rol(idades)
    exibir_frequencias(rol)

if __name__ == "__main__":
    main()