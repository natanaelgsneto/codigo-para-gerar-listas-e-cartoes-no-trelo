import requests

API_KEY = '9116e28fafc2e24b1b18ff417fea4dc8'
TOKEN = 'ATTA83b0dae8e025d5a203f37ffea918c4fd66f7d69d7ed03799d4ce84016f4a09833BB6908E'

BOARD_ID = 'rfKNrPwS'
LIST_NAME = 'Português'

# =========================**
# ESTRUTURA DOS DADOS
# =========================**

subjects = {
    "Ortografia": {
        "color": "blue",
        "items": [
            "Regras de acentuação",
            "Uso de hífen",
            "Novo acordo ortográfico",
            "Homônimos e parônimos",
            "Emprego de letras (G/J, S/Z, X/CH)"
        ]
    },
    "Morfologia": {
        "color": "green",
        "items": [
            "Classes de palavras",
            "Substantivo",
            "Verbo",
            "Pronome",
            "Adjetivo",
            "Advérbio",
            "Preposição",
            "Conjunção",
            "Interjeição",
            "Formação de palavras"
        ]
    },
    "Sintaxe": {
        "color": "yellow",
        "items": [
            "Frase, oração e período",
            "Sujeito e predicado",
            "Complementos verbais",
            "Concordância verbal",
            "Concordância nominal",
            "Regência verbal",
            "Regência nominal",
            "Crase",
            "Colocação pronominal"
        ]
    },
    "Pontuação": {
        "color": "red",
        "items": [
            "Uso da vírgula",
            "Ponto e vírgula",
            "Dois-pontos",
            "Travessão",
            "Aspas",
            "Parênteses"
        ]
    },
    "Semântica": {
        "color": "purple",
        "items": [
            "Sinônimos e antônimos",
            "Polissemia",
            "Denotação e conotação",
            "Figuras de linguagem",
            "Ambiguidade",
            "Coesão textual",
            "Coerência textual",
            "Interpretação de texto"
        ]
    }
}

# =========================
# FUNÇÕES
# =========================

def get_list_id(board_id, list_name):
    url = f"https://api.trello.com/1/boards/{board_id}/lists"
    params = {'key': API_KEY, 'token': TOKEN}

    r = requests.get(url, params=params)

    if r.status_code != 200:
        print("Erro ao buscar listas:", r.text)
        return None

    for lista in r.json():
        if lista['name'].lower() == list_name.lower():
            return lista['id']

    print("Lista não encontrada. Listas disponíveis:")
    for lista in r.json():
        print("-", lista['name'])

    return None


def create_label(board_id, name, color):
    url = "https://api.trello.com/1/labels"
    params = {
        'key': API_KEY,
        'token': TOKEN,
        'idBoard': board_id,
        'name': name,
        'color': color
    }

    r = requests.post(url, params=params)

    if r.status_code != 200:
        print("Erro ao criar label:", r.text)
        return None

    return r.json()['id']


def create_card(list_id, name):
    url = "https://api.trello.com/1/cards"
    params = {
        'key': API_KEY,
        'token': TOKEN,
        'idList': list_id,
        'name': name
    }

    r = requests.post(url, params=params)

    if r.status_code != 200:
        print("Erro ao criar card:", r.text)
        return None

    return r.json()['id']


def add_label_to_card(card_id, label_id):
    url = f"https://api.trello.com/1/cards/{card_id}/idLabels"
    params = {
        'key': API_KEY,
        'token': TOKEN,
        'value': label_id
    }

    r = requests.post(url, params=params)

    if r.status_code != 200:
        print("Erro ao adicionar label:", r.text)


def add_checklist(card_id, items):
    url = f"https://api.trello.com/1/cards/{card_id}/checklists"
    params = {
        'key': API_KEY,
        'token': TOKEN,
        'name': "Checklist"
    }

    r = requests.post(url, params=params)

    if r.status_code != 200:
        print("Erro ao criar checklist:", r.text)
        return

    checklist_id = r.json()['id']

    for item in items:
        item_url = f"https://api.trello.com/1/checklists/{checklist_id}/checkItems"
        item_params = {
            'key': API_KEY,
            'token': TOKEN,
            'name': item
        }
        requests.post(item_url, params=item_params)


# =========================
# EXECUÇÃO
# =========================

list_id = get_list_id(BOARD_ID, LIST_NAME)

if not list_id:
    print("❌ Lista não encontrada")
    exit()

for subject, info in subjects.items():
    print(f"Criando card: {subject}")

    card_id = create_card(list_id, subject)

    if card_id:
        label_id = create_label(BOARD_ID, subject, info["color"])

        if label_id:
            add_label_to_card(card_id, label_id)

        add_checklist(card_id, info["items"])

print("✅ Todos os cards foram criados com sucesso!")