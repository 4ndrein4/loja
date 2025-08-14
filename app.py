from flask import Flask, render_template, request, redirect, url_for
from database import db
from models import Produto, Categoria
from services.produto_service import ProdutoService
from services.categoria_service import CategoriaService

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///loja.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db.init_app(app)

produto_service = ProdutoService()
categoria_service = CategoriaService()

with app.app_context():
    db.create_all()

@app.route('/')
def index():
    return redirect(url_for('listar_produtos'))

@app.route('/categorias')
def listar_categorias():
    categorias = categoria_service.listar_categorias()
    return render_template('categoria_list.html', categorias=categorias)

@app.route('/categorias/criar', methods=['GET', 'POST'])
def criar_categoria():
    if request.method == 'POST':
        nome = request.form['nome']
        descricao = request.form['descricao']
        from models import Categoria
        categoria_service.criar_categoria(Categoria(nome=nome, descricao=descricao))
        return redirect(url_for('listar_categorias'))
    return render_template('categoria_form.html')

@app.route('/categorias/editar/<int:id>', methods=['GET', 'POST'])
def editar_categoria(id):
    categoria = categoria_service.buscar_categoria(id)
    if request.method == 'POST':
        categoria.nome = request.form['nome']
        categoria.descricao = request.form['descricao']
        categoria_service.atualizar_categoria()
        return redirect(url_for('listar_categorias'))
    return render_template('categoria_form.html', categoria=categoria)

@app.route('/categorias/deletar/<int:id>')
def deletar_categoria(id):
    categoria = categoria_service.buscar_categoria(id)
    categoria_service.deletar_categoria(categoria)
    return redirect(url_for('listar_categorias'))

@app.route('/produtos')
def listar_produtos():
    produtos = produto_service.listar_produtos()
    return render_template('produto_list.html', produtos=produtos)

@app.route('/produtos/criar', methods=['GET', 'POST'])
def criar_produto():
    categorias = categoria_service.listar_categorias()
    if request.method == 'POST':
        nome = request.form['nome']
        preco = float(request.form['preco'])
        estoque = int(request.form['estoque'])
        categoria_id = int(request.form['categoria_id'])
        from models import Produto
        produto_service.criar_produto(Produto(nome=nome, preco=preco, estoque=estoque, categoria_id=categoria_id))
        return redirect(url_for('listar_produtos'))
    return render_template('produto_form.html', categorias=categorias)

@app.route('/produtos/editar/<int:id>', methods=['GET', 'POST'])
def editar_produto(id):
    produto = produto_service.buscar_produto(id)
    categorias = categoria_service.listar_categorias()
    if request.method == 'POST':
        produto.nome = request.form['nome']
        produto.preco = float(request.form['preco'])
        produto.estoque = int(request.form['estoque'])
        produto.categoria_id = int(request.form['categoria_id'])
        produto_service.atualizar_produto()
        return redirect(url_for('listar_produtos'))
    return render_template('produto_form.html', produto=produto, categorias=categorias)

@app.route('/produtos/deletar/<int:id>')
def deletar_produto(id):
    produto = produto_service.buscar_produto(id)
    produto_service.deletar_produto(produto)
    return redirect(url_for('listar_produtos'))

if __name__ == '__main__':
    app.run(debug=True)
