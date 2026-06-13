from flask import render_template, redirect, url_for, flash, request
from app import app, db
from app.models import Product, Transaction
from app.forms import ProductForm, TransactionForm
from app.apriori import run_apriori

@app.route('/')
def index():
    products = Product.query.all()
    transactions = Transaction.query.all()
    return render_template('index.html', products=products, transactions=transactions)

@app.route('/add-product', methods=['GET', 'POST'])
def add_product():
    form = ProductForm()
    if form.validate_on_submit():
        product = Product(name=form.name.data, price=form.price.data, stock=form.stock.data)
        db.session.add(product)
        db.session.commit()
        flash('Produk berhasil ditambahkan!', 'success')
        return redirect(url_for('index'))
    return render_template('add_product.html', form=form)

@app.route('/add-transaction', methods=['GET', 'POST'])
def add_transaction():
    form = TransactionForm()
    if form.validate_on_submit():
        transaction = Transaction(items=form.items.data, total=form.total.data)
        db.session.add(transaction)
        db.session.commit()
        flash('Transaksi berhasil ditambahkan!', 'success')
        return redirect(url_for('index'))
    return render_template('add_transaction.html', form=form)

@app.route('/apriori-analysis')
def apriori_analysis():
    transactions = [t.items for t in Transaction.query.all()]
    rules = run_apriori(transactions)
    return render_template('apriori.html', rules=rules.to_html(classes='table table-striped'))