import dados
from dados import registrarHistorico
from tabulate import tabulate
from datetime import date
import requests

TIPOS_ANIMAL  = ["Bovino de Leite", "Caprino", "Ovino", "Suino/Leitao"]
STATUS_ANIMAL = ["Em Lactacao", "Para Engorda", "Disponivel para Venda", "Em Reproducao"]

def cadastrarAnimal():
    print("\n===== CADASTRAR ANIMAL =====")
    for i, t in enumerate(TIPOS_ANIMAL, 1):
        print(f"  {i} - {t}")
    try:
        tipo = TIPOS_ANIMAL[int(input("Tipo do animal: ")) - 1]
    except (ValueError, IndexError):
        print("Opcao invalida.")
        return

    identificacao = input("Identificacao (brinco/numero): ")

    for i, s in enumerate(STATUS_ANIMAL, 1):
        print(f"  {i} - {s}")
    try:
        status = STATUS_ANIMAL[int(input("Status: ")) - 1]
    except (ValueError, IndexError):
        print("Opcao invalida.")
        return

    animal = {
        "codigo":        len(dados.rebanho) + 1,
        "tipo":          tipo,
        "identificacao": identificacao,
        "status":        status
    }
    dados.rebanho.append(animal)
    print(f"Animal '{identificacao}' cadastrado com codigo #{animal['codigo']}.")


def listarAnimais():
    print("\n===== REBANHO =====")
    if not dados.rebanho:
        print("Nenhum animal cadastrado.")
        return
    tabela = [[a["codigo"], a["tipo"], a["identificacao"], a["status"]] for a in dados.rebanho]
    print(tabulate(tabela, headers=["#", "Tipo", "Identificacao", "Status"], tablefmt="rounded_outline"))


def buscarAnimal():
    print("\n===== BUSCAR ANIMAL =====")
    termo = input("Digite identificacao ou tipo: ").lower()
    resultado = [a for a in dados.rebanho
                 if termo in a["identificacao"].lower() or termo in a["tipo"].lower()]
    if not resultado:
        print("Nenhum animal encontrado.")
    else:
        tabela = [[a["codigo"], a["tipo"], a["identificacao"], a["status"]] for a in resultado]
        print(tabulate(tabela, headers=["#", "Tipo", "Identificacao", "Status"], tablefmt="rounded_outline"))


def atualizarAnimal():
    listarAnimais()
    try:
        codigo = int(input("Codigo do animal a atualizar: "))
    except ValueError:
        print("Codigo invalido.")
        return

    for a in dados.rebanho:
        if a["codigo"] == codigo:
            print("1 - Identificacao   2 - Tipo   3 - Status")
            op = input("O que atualizar? ")
            if op == "1":
                a["identificacao"] = input("Nova identificacao: ")
                print("Identificacao atualizada.")
            elif op == "2":
                for i, t in enumerate(TIPOS_ANIMAL, 1):
                    print(f"  {i} - {t}")
                try:
                    a["tipo"] = TIPOS_ANIMAL[int(input("Novo tipo: ")) - 1]
                    print("Tipo atualizado.")
                except (ValueError, IndexError):
                    print("Opcao invalida.")
            elif op == "3":
                for i, s in enumerate(STATUS_ANIMAL, 1):
                    print(f"  {i} - {s}")
                try:
                    a["status"] = STATUS_ANIMAL[int(input("Novo status: ")) - 1]
                    print("Status atualizado.")
                except (ValueError, IndexError):
                    print("Opcao invalida.")
            return
    print("Animal nao encontrado.")


def removerAnimal():
    listarAnimais()
    try:
        codigo = int(input("Codigo do animal a remover: "))
    except ValueError:
        print("Codigo invalido.")
        return
    for a in dados.rebanho:
        if a["codigo"] == codigo:
            dados.rebanho.remove(a)
            for i, animal in enumerate(dados.rebanho):
                animal["codigo"] = i + 1
            print("Animal removido com sucesso.")
            return
    print("Animal nao encontrado.")


def menuRebanho():
    op = ""
    while op != "0":
        print("""
===== GERENCIAR REBANHO =====
  1 - Cadastrar Animal
  2 - Listar Animais
  3 - Buscar Animal
  4 - Atualizar Animal
  5 - Remover Animal
  0 - Voltar""")
        op = input("Opcao: ")
        acoes = {"1": cadastrarAnimal, "2": listarAnimais,
                 "3": buscarAnimal,    "4": atualizarAnimal, "5": removerAnimal}
        if op in acoes:
            acoes[op]()
        elif op != "0":
            print("Opcao invalida.")

def registrarProducaoLeite():
    print("\n===== REGISTRAR PRODUCAO DE LEITE =====")
    data = input("Data (DD/MM/AAAA): ")
    try:
        litros = float(input("Litros ordenhados: "))
    except ValueError:
        print("Valor invalido.")
        return

    dados.producao.append({"data": data, "litros": litros})

    for e in dados.estoque:
        if e["produto"] == "Leite":
            e["quantidade"] += litros
            registrarHistorico("producao", "Leite", litros)
            print(f"{litros}L de leite registrados e adicionados ao estoque.")
            return

    dados.estoque.append({
        "codigo": len(dados.estoque) + 1, "produto": "Leite",
        "quantidade": litros, "unidade": "L", "preco": 3.50
    })
    registrarHistorico("producao", "Leite", litros)
    print(f"{litros}L de leite registrados e adicionados ao estoque.")


def adicionarProdutoEstoque():
    print("\n===== ADICIONAR PRODUTO AO ESTOQUE =====")
    print("  1-Queijo Coalho  2-Queijo Manteiga  3-Queijo Minas  4-Requeijao  5-Outro")
    op    = input("Produto: ")
    nomes = ["Queijo Coalho", "Queijo Manteiga", "Queijo Minas", "Requeijao"]

    if op == "5":
        nomeProduto = input("Nome do produto: ")
    elif op in ("1","2","3","4"):
        nomeProduto = nomes[int(op) - 1]
    else:
        print("Opcao invalida.")
        return

    try:
        quantidade = float(input("Quantidade (kg): "))
        preco      = float(input("Preco por kg (R$): "))
    except ValueError:
        print("Valor invalido.")
        return

    for e in dados.estoque:
        if e["produto"] == nomeProduto:
            e["quantidade"] += quantidade
            e["preco"]       = preco
            registrarHistorico("entrada", nomeProduto, quantidade)
            print(f"Produto '{nomeProduto}' atualizado no estoque.")
            return

    dados.estoque.append({
        "codigo": len(dados.estoque) + 1, "produto": nomeProduto,
        "quantidade": quantidade, "unidade": "kg", "preco": preco
    })
    registrarHistorico("entrada", nomeProduto, quantidade)
    print(f"Produto '{nomeProduto}' adicionado ao estoque.")


def listarEstoque():
    print("\n===== ESTOQUE =====")
    if not dados.estoque:
        print("Estoque vazio.")
        return
    tabela = [[e["codigo"], e["produto"], f"{e['quantidade']} {e['unidade']}", f"R$ {e['preco']:.2f}"]
              for e in dados.estoque]
    print(tabulate(tabela, headers=["#", "Produto", "Quantidade", "Preco/un"], tablefmt="rounded_outline"))


def verHistoricoProducao():
    print("\n===== HISTORICO DE PRODUCAO DE LEITE =====")
    if not dados.producao:
        print("Nenhum registro.")
        return
    tabela = [[p["data"], f"{p['litros']} L"] for p in dados.producao]
    total  = sum(p["litros"] for p in dados.producao)
    print(tabulate(tabela, headers=["Data", "Litros"], tablefmt="rounded_outline"))
    print(f"  TOTAL: {total} L")


def menuProducao():
    op = ""
    while op != "0":
        print("""
===== PRODUCAO E DERIVADOS =====
  1 - Registrar Producao Diaria de Leite
  2 - Adicionar Produto ao Estoque
  3 - Ver Estoque
  4 - Historico de Producao de Leite
  0 - Voltar""")
        op = input("Opcao: ")
        acoes = {"1": registrarProducaoLeite, "2": adicionarProdutoEstoque,
                 "3": listarEstoque,          "4": verHistoricoProducao}
        if op in acoes:
            acoes[op]()
        elif op != "0":
            print("Opcao invalida.")

def efetuarCompra():
    print("\n===== EFETUAR COMPRA =====")
    listarEstoque()
    if not dados.estoque:
        return

    itensDaCompra = []
    total         = 0.0

    while True:
        try:
            cod = int(input("\nCodigo do produto (0 para finalizar): "))
        except ValueError:
            print("Codigo invalido.")
            continue

        if cod == 0:
            break

        item = next((e for e in dados.estoque if e["codigo"] == cod), None)
        if not item:
            print("Produto nao encontrado.")
            continue
        if item["quantidade"] <= 0:
            print("Produto sem estoque.")
            continue

        print(f"  {item['produto']} | Disponivel: {item['quantidade']} {item['unidade']} | R$ {item['preco']:.2f}")
        try:
            qtd = float(input("Quantidade desejada: "))
        except ValueError:
            print("Quantidade invalida.")
            continue

        if qtd > item["quantidade"]:
            print(f"Indisponivel. Estoque atual: {item['quantidade']}")
            continue

        subtotal = qtd * item["preco"]
        itensDaCompra.append({
            "produto":       item["produto"],
            "quantidade":    qtd,
            "unidade":       item["unidade"],
            "precoUnitario": item["preco"],
            "subtotal":      subtotal
        })
        item["quantidade"] -= qtd
        total += subtotal
        print(f"  Adicionado: {qtd} {item['unidade']} de {item['produto']} | Subtotal: R$ {subtotal:.2f}")

    if not itensDaCompra:
        print("Nenhum item comprado.")
        return

    print("\n===== RESUMO DA COMPRA =====")
    tabela = [[it["produto"], f"{it['quantidade']} {it['unidade']}",
               f"R$ {it['precoUnitario']:.2f}", f"R$ {it['subtotal']:.2f}"]
              for it in itensDaCompra]
    print(tabulate(tabela, headers=["Produto", "Qtd", "Preco/un", "Subtotal"], tablefmt="rounded_outline"))
    print(f"  TOTAL: R$ {total:.2f}")

    confirmar = input("\nConfirmar compra? (s/n): ")
    if confirmar.lower() == "s":
        venda = {
            "codigo":       len(dados.vendas) + 1,
            "loginCliente": dados.usuario_logado[0]["login"],
            "nomeCliente":  dados.usuario_logado[0]["nome"],
            "itens":        itensDaCompra,
            "total":        total,
            "data":         date.today().strftime("%d/%m/%Y")
        }
        dados.vendas.append(venda)
        for it in itensDaCompra:
            registrarHistorico("venda", it["produto"], it["quantidade"])
        print("Compra realizada com sucesso!")
        return venda
    else:
        for it in itensDaCompra:
            for e in dados.estoque:
                if e["produto"] == it["produto"]:
                    e["quantidade"] += it["quantidade"]
                    break
        print("Compra cancelada. Estoque restaurado.")
        return None

def _buscarClima(cidade):
    """R12 - Consulta clima via Open-Meteo (sem chave de API)."""
    try:

        geo = requests.get(
            "https://geocoding-api.open-meteo.com/v1/search",
            params={"name": cidade, "count": 1, "language": "pt", "format": "json"},
            timeout=5
        )
        geo.raise_for_status()
        res = geo.json().get("results")
        if not res:
            return None

        lat, lon = res[0]["latitude"], res[0]["longitude"]
        nome_local = res[0].get("name", cidade)

        clima = requests.get(
            "https://api.open-meteo.com/v1/forecast",
            params={
                "latitude": lat, "longitude": lon,
                "daily": "temperature_2m_max,temperature_2m_min,precipitation_sum,weathercode",
                "timezone": "America/Sao_Paulo", "forecast_days": 1
            },
            timeout=5
        )
        clima.raise_for_status()
        d = clima.json()["daily"]

        codigos = {0:"Ceu limpo", 1:"Principalmente limpo", 2:"Parcialmente nublado",
                   3:"Nublado", 45:"Neblina", 48:"Neblina com gelo",
                   51:"Garoa leve", 61:"Chuva leve", 63:"Chuva moderada",
                   65:"Chuva forte", 71:"Neve leve", 80:"Chuva fraca",
                   95:"Tempestade", 99:"Tempestade com granizo"}
        cod  = d["weathercode"][0]
        desc = codigos.get(cod, f"Codigo {cod}")

        return {
            "local":    nome_local,
            "max":      d["temperature_2m_max"][0],
            "min":      d["temperature_2m_min"][0],
            "chuva_mm": d["precipitation_sum"][0],
            "descricao": desc
        }
    except Exception:
        return None


def agendarRetirada(ultimaVenda=None):
    print("\n===== AGENDAR RETIRADA / TRANSPORTE =====")

    cidade = input("Cidade para verificar o clima no dia da retirada (Enter para pular): ").strip()
    if cidade:
        print("  Consultando previsao do tempo...")
        clima = _buscarClima(cidade)
        if clima:
            print(f"\n  Previsao para {clima['local']}:")
            print(f"    Tempo:  {clima['descricao']}")
            print(f"    Max/Min: {clima['max']}°C / {clima['min']}°C")
            print(f"    Chuva:  {clima['chuva_mm']} mm")
            if clima["chuva_mm"] > 10:
                print("  *** ATENCAO: Chuva prevista! Considere remarcar o transporte. ***")
        else:
            print("  Nao foi possivel obter a previsao (sem conexao ou cidade invalida).")

    print("\n  1-Leite  2-Queijos/Derivados  3-Animais  4-Outro")
    op = input("O que deseja retirar? ")
    descricoes = {"1": "Retirada de Leite", "2": "Retirada de Queijos/Derivados", "3": "Retirada de Animais"}
    descricao = descricoes.get(op) or input("Descreva o que sera retirado: ")

    data    = input("Data de retirada (DD/MM/AAAA): ")
    horario = input("Horario (HH:MM): ")

    agendamento = {
        "codigo":    len(dados.usuario_logado[0]["agendamentos"]) + 1,
        "descricao": descricao,
        "data":      data,
        "horario":   horario
    }
    dados.usuario_logado[0]["agendamentos"].append(agendamento)

    u = dados.usuario_logado[0]
    print("\n" + "="*50)
    print("        RECIBO / TICKET DE CARGA")
    print("        Fazenda Sertao")
    print("="*50)
    print(f"  Cliente : {u['nome']}")
    print(f"  Login   : {u['login']}")
    print(f"  Data    : {data}   Horario: {horario}")
    print(f"  Carga   : {descricao}")
    if ultimaVenda:
        print("\n  --- Itens da Compra Vinculada ---")
        tabela = [[it["produto"], f"{it['quantidade']} {it['unidade']}", f"R$ {it['subtotal']:.2f}"]
                  for it in ultimaVenda["itens"]]
        print(tabulate(tabela, headers=["Produto", "Qtd", "Subtotal"], tablefmt="simple"))
        print(f"\n  TOTAL DA COMPRA: R$ {ultimaVenda['total']:.2f}")
    print("="*50)
    print("  Agendamento confirmado!")


def verMeusAgendamentos():
    print("\n===== MEUS AGENDAMENTOS =====")
    ags = dados.usuario_logado[0]["agendamentos"]
    if not ags:
        print("Nenhum agendamento registrado.")
        return
    tabela = [[ag["codigo"], ag["descricao"], ag["data"], ag["horario"]] for ag in ags]
    print(tabulate(tabela, headers=["#", "Descricao", "Data", "Horario"], tablefmt="rounded_outline"))


def gerarRelatorio():
    print("\n" + "="*55)
    print("        RELATORIO GERAL DA FAZENDA SERTAO")
    print("="*55)

    # Animais por tipo
    contagem = {}
    for a in dados.rebanho:
        contagem[a["tipo"]] = contagem.get(a["tipo"], 0) + 1
    print("\n  REBANHO - Animais por Tipo:")
    if contagem:
        print(tabulate([[t, q] for t, q in contagem.items()],
                       headers=["Tipo", "Qtd"], tablefmt="rounded_outline"))
    else:
        print("  Nenhum animal cadastrado.")

    # Estoque
    print("\n  ESTOQUE:")
    if dados.estoque:
        tabela = [[e["produto"], f"{e['quantidade']} {e['unidade']}", f"R$ {e['preco']:.2f}"]
                  for e in dados.estoque]
        print(tabulate(tabela, headers=["Produto", "Quantidade", "Preco/un"], tablefmt="rounded_outline"))
    else:
        print("  Estoque vazio.")

    # Producao de leite
    totalLeite = sum(p["litros"] for p in dados.producao)
    print(f"\n  PRODUCAO TOTAL DE LEITE: {totalLeite} L  ({len(dados.producao)} registros)")

    # Vendas
    totalVendas = sum(v["total"] for v in dados.vendas)
    print(f"  TOTAL DE VENDAS: R$ {totalVendas:.2f}  ({len(dados.vendas)} pedidos)")
    print("="*55)


def verHistoricoMovimentacao():
    """R13 - Historico de movimentacao do estoque."""
    print("\n===== HISTORICO DE MOVIMENTACAO =====")
    if not dados.historico:
        print("Nenhuma movimentacao registrada.")
        return
    tabela = [[h["data"], h["acao"].upper(), h["item"], h["qtd"]] for h in dados.historico]
    print(tabulate(tabela, headers=["Data", "Acao", "Item", "Qtd"], tablefmt="rounded_outline"))


# ══════════════════════════════════════════════════════════════
#  MENUS
# ══════════════════════════════════════════════════════════════

def menuAdm():
    while True:
        print("""
===== MENU ADM - FAZENDA SERTAO =====
  1 - Gerenciar Rebanho
  2 - Producao e Derivados
  3 - Listar Usuarios
  4 - Relatorio Geral (Dashboard)
  5 - Historico de Movimentacao
  0 - Logout""")
        op = input("Opcao: ")
        if op == "1":
            menuRebanho()
        elif op == "2":
            menuProducao()
        elif op == "3":
            import autentifica; autentifica.listarUsuarios()
        elif op == "4":
            gerarRelatorio()
        elif op == "5":
            verHistoricoMovimentacao()
        elif op == "0":
            import autentifica; autentifica.fazerLogout()
            break
        else:
            print("Opcao invalida.")


def menuCliente():
    ultimaVenda = None
    while True:
        print("""
===== MENU CLIENTE - FAZENDA SERTAO =====
  1 - Ver Estoque e Efetuar Compra
  2 - Agendar Retirada / Transporte
  3 - Meus Agendamentos
  0 - Logout""")
        op = input("Opcao: ")
        if op == "1":
            ultimaVenda = efetuarCompra()
        elif op == "2":
            agendarRetirada(ultimaVenda)
        elif op == "3":
            verMeusAgendamentos()
        elif op == "0":
            import autentifica; autentifica.fazerLogout()
            break
        else:
            print("Opcao invalida.")
print('programa iniciado')