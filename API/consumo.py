import requests
import json

BASE_URL = "http://127.0.0.1:5000"


print("\n ok?")
resp = requests.get(f"{BASE_URL}/")
print("Status:", resp.status_code)
print("Resposta:", resp.text)


print("\n endpoint string")
resp = requests.get(f"{BASE_URL}/produtos/consulta/Dell") 
print("Status:", resp.status_code)
print(json.dumps(resp.json(), indent=2, ensure_ascii=False))


print("\n busca id")
resp = requests.get(f"{BASE_URL}/produtos/id/3")
print("Status:", resp.status_code)
print(json.dumps(resp.json(), indent=2, ensure_ascii=False))


print("\n adicionanndo produto")
novo_produto = {
    "nome": "Fone JBL",
    "categoria": "Eletrônicos",
    "preco": 199.90,
    "estoque": 12
}
resp = requests.post(f"{BASE_URL}/produtos", json=novo_produto)
print("Status:", resp.status_code)
print(json.dumps(resp.json(), indent=2, ensure_ascii=False))


print("\n atualizando produto 2") 
atualizacao = {
    "estoque": 99,
    "preco": 79.90
}
resp = requests.put(f"{BASE_URL}/produtos/2", json=atualizacao)
print("Status:", resp.status_code)
print(json.dumps(resp.json(), indent=2, ensure_ascii=False))


print("\n testando filtro")
filtros = {"categoria": "Eletrônicos", "estoque": 25}
resp = requests.post(f"{BASE_URL}/produtos/filtrar", json=filtros)
print("Status:", resp.status_code)
print(json.dumps(resp.json(), indent=2, ensure_ascii=False))


print("\n deletando produto 5")
resp = requests.delete(f"{BASE_URL}/produtos/5")
print("Status:", resp.status_code)
print(json.dumps(resp.json(), indent=2, ensure_ascii=False))
