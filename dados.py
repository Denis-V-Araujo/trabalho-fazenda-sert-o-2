from datetime import date

usuarios  = []
rebanho   = []
estoque   = []
producao  = []
vendas    = []
historico = []  

usuario_logado = [None]

usuarios.append({"codigo": 1, "nome": "Jose Administrador", "login": "adm",     "senha": "adm123",     "perfil": "ADM",     "agendamentos": []})
usuarios.append({"codigo": 2, "nome": "Maria Cliente",      "login": "cliente", "senha": "cliente123", "perfil": "CLIENTE", "agendamentos": []})

rebanho.append({"codigo": 1, "tipo": "Bovino de Leite", "identificacao": "BOV-001", "status": "Em Lactacao"})
rebanho.append({"codigo": 2, "tipo": "Bovino de Leite", "identificacao": "BOV-002", "status": "Em Lactacao"})
rebanho.append({"codigo": 3, "tipo": "Caprino",         "identificacao": "CAP-001", "status": "Para Engorda"})
rebanho.append({"codigo": 4, "tipo": "Suino/Leitao",    "identificacao": "SUI-001", "status": "Disponivel para Venda"})
rebanho.append({"codigo": 5, "tipo": "Ovino",           "identificacao": "OVI-001", "status": "Em Reproducao"})

estoque.append({"codigo": 1, "produto": "Leite",           "quantidade": 200.0, "unidade": "L",  "preco": 3.50})
estoque.append({"codigo": 2, "produto": "Queijo Coalho",   "quantidade": 50.0,  "unidade": "kg", "preco": 35.00})
estoque.append({"codigo": 3, "produto": "Queijo Manteiga", "quantidade": 30.0,  "unidade": "kg", "preco": 45.00})
estoque.append({"codigo": 4, "produto": "Requeijao",       "quantidade": 20.0,  "unidade": "kg", "preco": 28.00})

def registrarHistorico(acao, item, qtd):
    historico.append({
        "data":  date.today().strftime("%d/%m/%Y"),
        "acao":  acao,
        "item":  item,
        "qtd":   qtd
    })