produtos = [
    {"id": 1, "nome": "Notebook Dell Inspiron", "categoria": "Eletrônicos", "preco": 2500.00, "estoque": 15},
    {"id": 2, "nome": "Mouse Logitech MX Master", "categoria": "Eletrônicos", "preco": 89.90, "estoque": 50},
    {"id": 3, "nome": "Teclado Mecânico Redragon", "categoria": "Eletrônicos", "preco": 299.90, "estoque": 30},
    {"id": 4, "nome": "Monitor Samsung 24\"", "categoria": "Eletrônicos", "preco": 899.00, "estoque": 20},
    {"id": 5, "nome": "Cadeira Gamer ThunderX3", "categoria": "Móveis", "preco": 1200.00, "estoque": 10},
    {"id": 6, "nome": "Mesa Escritório Madeira", "categoria": "Móveis", "preco": 450.00, "estoque": 8},
    {"id": 7, "nome": "Headphone Sony WH-1000XM4", "categoria": "Eletrônicos", "preco": 350.00, "estoque": 25},
    {"id": 8, "nome": "Webcam Logitech C920", "categoria": "Eletrônicos", "preco": 150.00, "estoque": 40},
    {"id": 9, "nome": "Impressora HP LaserJet", "categoria": "Eletrônicos", "preco": 650.00, "estoque": 12},
    {"id": 10, "nome": "Tablet Samsung Galaxy Tab", "categoria": "Eletrônicos", "preco": 1200.00, "estoque": 18},
    {"id": 11, "nome": "Smartphone iPhone 15", "categoria": "Eletrônicos", "preco": 3500.00, "estoque": 22},
    {"id": 12, "nome": "Smart TV LG 55\"", "categoria": "Eletrônicos", "preco": 2800.00, "estoque": 7},
    {"id": 13, "nome": "Geladeira Brastemp Frost Free", "categoria": "Eletrodomésticos", "preco": 2200.00, "estoque": 5},
    {"id": 14, "nome": "Fogão Brastemp 4 Bocas", "categoria": "Eletrodomésticos", "preco": 850.00, "estoque": 9},
    {"id": 15, "nome": "Máquina de Lavar Samsung", "categoria": "Eletrodomésticos", "preco": 1500.00, "estoque": 6},
    {"id": 16, "nome": "Micro-ondas Panasonic", "categoria": "Eletrodomésticos", "preco": 450.00, "estoque": 15},
    {"id": 17, "nome": "Liquidificador Mondial", "categoria": "Eletrodomésticos", "preco": 120.00, "estoque": 30},
    {"id": 18, "nome": "Ventilador Arno", "categoria": "Eletrodomésticos", "preco": 180.00, "estoque": 25},
    {"id": 19, "nome": "Air Fryer Philco", "categoria": "Eletrodomésticos", "preco": 350.00, "estoque": 18},
    {"id": 20, "nome": "Cafeteira Nespresso", "categoria": "Eletrodomésticos", "preco": 280.00, "estoque": 20},
    {"id": 21, "nome": "Processador de Alimentos", "categoria": "Eletrodomésticos", "preco": 220.00, "estoque": 12},
    {"id": 22, "nome": "Aspirador de Pó Electrolux", "categoria": "Eletrodomésticos", "preco": 190.00, "estoque": 14},
    {"id": 23, "nome": "Ferro de Passar Roupa", "categoria": "Eletrodomésticos", "preco": 80.00, "estoque": 35},
    {"id": 24, "nome": "Batedeira Planetária", "categoria": "Eletrodomésticos", "preco": 320.00, "estoque": 10},
    {"id": 25, "nome": "Purificador de Água", "categoria": "Eletrodomésticos", "preco": 280.00, "estoque": 8},
    {"id": 26, "nome": "Notebook Gamer Acer", "categoria": "Eletrônicos", "preco": 4200.00, "estoque": 7},
    {"id": 27, "nome": "PlayStation 5", "categoria": "Eletrônicos", "preco": 3800.00, "estoque": 4},
    {"id": 28, "nome": "Xbox Series X", "categoria": "Eletrônicos", "preco": 3600.00, "estoque": 6},
    {"id": 29, "nome": "Nintendo Switch", "categoria": "Eletrônicos", "preco": 2200.00, "estoque": 9},
    {"id": 30, "nome": "Smartwatch Apple Watch", "categoria": "Eletrônicos", "preco": 1800.00, "estoque": 12},
    {"id": 31, "nome": "Tablet Apple iPad", "categoria": "Eletrônicos", "preco": 2800.00, "estoque": 8},
    {"id": 32, "nome": "Fone de Ouvido JBL", "categoria": "Eletrônicos", "preco": 150.00, "estoque": 40},
    {"id": 33, "nome": "Caixa de Som Bluetooth", "categoria": "Eletrônicos", "preco": 220.00, "estoque": 25},
    {"id": 34, "nome": "Roteador Wi-Fi TP-Link", "categoria": "Eletrônicos", "preco": 120.00, "estoque": 30},
    {"id": 35, "nome": "HD Externo Seagate 1TB", "categoria": "Eletrônicos", "preco": 280.00, "estoque": 18},
    {"id": 36, "nome": "Sofá 3 Lugares", "categoria": "Móveis", "preco": 1200.00, "estoque": 5},
    {"id": 37, "nome": "Cama Box Casal", "categoria": "Móveis", "preco": 800.00, "estoque": 7},
    {"id": 38, "nome": "Guarda-Roupa 6 Portas", "categoria": "Móveis", "preco": 950.00, "estoque": 4},
    {"id": 39, "nome": "Estante de Livros", "categoria": "Móveis", "preco": 350.00, "estoque": 12},
    {"id": 40, "nome": "Mesa de Centro", "categoria": "Móveis", "preco": 280.00, "estoque": 15},
    {"id": 41, "nome": "Cadeira de Escritório", "categoria": "Móveis", "preco": 320.00, "estoque": 20},
    {"id": 42, "nome": "Rack para TV", "categoria": "Móveis", "preco": 420.00, "estoque": 8},
    {"id": 43, "nome": "Criado Mudo", "categoria": "Móveis", "preco": 180.00, "estoque": 25},
    {"id": 44, "nome": "Painel para TV", "categoria": "Móveis", "preco": 550.00, "estoque": 6},
    {"id": 45, "nome": "Balcão para Cozinha", "categoria": "Móveis", "preco": 680.00, "estoque": 3},
    {"id": 46, "nome": "Camiseta Básica", "categoria": "Vestuário", "preco": 29.90, "estoque": 100},
    {"id": 47, "nome": "Calça Jeans", "categoria": "Vestuário", "preco": 89.90, "estoque": 60},
    {"id": 48, "nome": "Tênis Esportivo", "categoria": "Vestuário", "preco": 199.90, "estoque": 45},
    {"id": 49, "nome": "Moletom com Capuz", "categoria": "Vestuário", "preco": 79.90, "estoque": 35},
    {"id": 50, "nome": "Jaqueta Corta Vento", "categoria": "Vestuário", "preco": 120.00, "estoque": 28},
    {"id": 51, "nome": "Blusa de Frio", "categoria": "Vestuário", "preco": 65.00, "estoque": 40},
    {"id": 52, "nome": "Bermuda Tactel", "categoria": "Vestuário", "preco": 45.00, "estoque": 55},
    {"id": 53, "nome": "Vestido Floral", "categoria": "Vestuário", "preco": 89.00, "estoque": 30},
    {"id": 54, "nome": "Sapato Social", "categoria": "Vestuário", "preco": 150.00, "estoque": 25},
    {"id": 55, "nome": "Sandália Feminina", "categoria": "Vestuário", "preco": 65.00, "estoque": 38},
    {"id": 56, "nome": "Bola de Futebol", "categoria": "Esportes", "preco": 45.00, "estoque": 50},
    {"id": 57, "nome": "Raquete de Tênis", "categoria": "Esportes", "preco": 120.00, "estoque": 20},
    {"id": 58, "nome": "Luvas de Boxe", "categoria": "Esportes", "preco": 85.00, "estoque": 25},
    {"id": 59, "nome": "Corda para Pular", "categoria": "Esportes", "preco": 25.00, "estoque": 60},
    {"id": 60, "nome": "Halteres 5kg", "categoria": "Esportes", "preco": 65.00, "estoque": 30},
    {"id": 61, "nome": "Colchonete para Yoga", "categoria": "Esportes", "preco": 45.00, "estoque": 40},
    {"id": 62, "nome": "Bicicleta Ergométrica", "categoria": "Esportes", "preco": 850.00, "estoque": 8},
    {"id": 63, "nome": "Esteira Elétrica", "categoria": "Esportes", "preco": 1200.00, "estoque": 5},
    {"id": 64, "nome": "Kit de Natação", "categoria": "Esportes", "preco": 75.00, "estoque": 35},
    {"id": 65, "nome": "Mochila de Trekking", "categoria": "Esportes", "preco": 150.00, "estoque": 22},
    {"id": 66, "nome": "Livro - Dom Casmurro", "categoria": "Livros", "preco": 25.00, "estoque": 80},
    {"id": 67, "nome": "Livro - O Cortiço", "categoria": "Livros", "preco": 28.00, "estoque": 65},
    {"id": 68, "nome": "Livro - 1984", "categoria": "Livros", "preco": 32.00, "estoque": 45},
    {"id": 69, "nome": "Livro - Harry Potter", "categoria": "Livros", "preco": 35.00, "estoque": 55},
    {"id": 70, "nome": "Livro - O Senhor dos Anéis", "categoria": "Livros", "preco": 38.00, "estoque": 40},
    {"id": 71, "nome": "Caderno Universitário", "categoria": "Papelaria", "preco": 15.00, "estoque": 200},
    {"id": 72, "nome": "Caneta Esferográfica", "categoria": "Papelaria", "preco": 2.50, "estoque": 500},
    {"id": 73, "nome": "Lápis Grafite", "categoria": "Papelaria", "preco": 1.50, "estoque": 300},
    {"id": 74, "nome": "Borracha Branca", "categoria": "Papelaria", "preco": 1.00, "estoque": 400},
    {"id": 75, "nome": "Apontador", "categoria": "Papelaria", "preco": 3.00, "estoque": 150},
    {"id": 76, "nome": "Shampoo Anticaspa", "categoria": "Beleza", "preco": 18.00, "estoque": 120},
    {"id": 77, "nome": "Condicionador Hidratante", "categoria": "Beleza", "preco": 16.00, "estoque": 110},
    {"id": 78, "nome": "Sabonete Líquido", "categoria": "Beleza", "preco": 8.00, "estoque": 180},
    {"id": 79, "nome": "Creme para as Mãos", "categoria": "Beleza", "preco": 12.00, "estoque": 90},
    {"id": 80, "nome": "Desodorante Roll On", "categoria": "Beleza", "preco": 14.00, "estoque": 130},
    {"id": 81, "nome": "Pasta de Dente", "categoria": "Beleza", "preco": 6.00, "estoque": 200},
    {"id": 82, "nome": "Escova de Dentes", "categoria": "Beleza", "preco": 5.00, "estoque": 250},
    {"id": 83, "nome": "Fio Dental", "categoria": "Beleza", "preco": 4.00, "estoque": 180},
    {"id": 84, "nome": "Perfume Masculino", "categoria": "Beleza", "preco": 85.00, "estoque": 35},
    {"id": 85, "nome": "Perfume Feminino", "categoria": "Beleza", "preco": 95.00, "estoque": 40},
    {"id": 86, "nome": "Arroz 5kg", "categoria": "Alimentos", "preco": 25.00, "estoque": 150},
    {"id": 87, "nome": "Feijão 1kg", "categoria": "Alimentos", "preco": 8.00, "estoque": 200},
    {"id": 88, "nome": "Açúcar 1kg", "categoria": "Alimentos", "preco": 4.50, "estoque": 180},
    {"id": 89, "nome": "Café 500g", "categoria": "Alimentos", "preco": 12.00, "estoque": 120},
    {"id": 90, "nome": "Óleo de Soja 900ml", "categoria": "Alimentos", "preco": 7.00, "estoque": 160},
    {"id": 91, "nome": "Leite Integral 1L", "categoria": "Alimentos", "preco": 5.00, "estoque": 300},
    {"id": 92, "nome": "Manteiga 200g", "categoria": "Alimentos", "preco": 8.00, "estoque": 100},
    {"id": 93, "nome": "Queijo Mussarela", "categoria": "Alimentos", "preco": 28.00, "estoque": 80},
    {"id": 94, "nome": "Presunto Cozido", "categoria": "Alimentos", "preco": 22.00, "estoque": 75},
    {"id": 95, "nome": "Pão de Forma", "categoria": "Alimentos", "preco": 6.00, "estoque": 120},
    {"id": 96, "nome": "Refrigerante Coca-Cola 2L", "categoria": "Bebidas", "preco": 9.00, "estoque": 200},
    {"id": 97, "nome": "Suco de Laranja 1L", "categoria": "Bebidas", "preco": 7.00, "estoque": 150},
    {"id": 98, "nome": "Água Mineral 500ml", "categoria": "Bebidas", "preco": 2.00, "estoque": 400},
    {"id": 99, "nome": "Cerveja Heineken", "categoria": "Bebidas", "preco": 5.00, "estoque": 180},
    {"id": 100, "nome": "Vinho Tinto Seco", "categoria": "Bebidas", "preco": 35.00, "estoque": 60}
]


def all_produtos():
    return produtos

def produto_id(id):
    for produto in produtos:
        if produto['id'] == id:
            return produto
    return None

def add_produto(produto):
    novo_id = max([p['id'] for p in produtos]) + 1
    produto['id'] = novo_id
    produtos.append(produto)
    return produto

def atualiza_produto(id, dados):
    produto = produto_id(id)
    if produto is None:
        return None
    
    for campo, novo_valor in dados.items():
        if campo in produto and campo != 'id':
            produto[campo] = novo_valor
            
    return produto


def deleta_produto(id):
    global produtos
    produtos = [p for p in produtos if p['id'] != id]
    return True