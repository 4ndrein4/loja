
# Projeto Loja Flask

## Descrição do Projeto
Este projeto implementa uma aplicação de **loja** usando **Flask** e **SQLite**, com CRUD completo para duas entidades principais: **Categoria** e **Produto**.

## Entidades

### Categoria
- **id**: identificador único da categoria.
- **nome**: nome da categoria.
- **descricao**: descrição da categoria.
- **produtos**: lista de produtos que pertencem a esta categoria (relacionamento 1:N).

### Produto
- **id**: identificador único do produto.
- **nome**: nome do produto.
- **preco**: preço do produto.
- **estoque**: quantidade disponível em estoque.
- **categoria_id**: chave estrangeira que indica a categoria do produto.

## Relacionamento
- Cada **Produto** pertence a uma **Categoria**.
- Uma **Categoria** pode ter **vários Produtos**.

## Como executar
1. Instalar dependências: pip install flask flask_sqlalchemy
2. Rodar a aplicação: python app.py
3. Acessar no navegador: http://127.0.0.1:5000/