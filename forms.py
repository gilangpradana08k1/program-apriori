from flask_wtf import FlaskForm
from wtforms import StringField, FloatField, IntegerField, SubmitField
from wtforms.validators import DataRequired

class ProductForm(FlaskForm):
    name = StringField('Nama Produk', validators=[DataRequired()])
    price = FloatField('Harga', validators=[DataRequired()])
    stock = IntegerField('Stok', validators=[DataRequired()])
    submit = SubmitField('Simpan')

class TransactionForm(FlaskForm):
    items = StringField('Daftar Barang', validators=[DataRequired()])
    total = FloatField('Total Harga', validators=[DataRequired()])
    submit = SubmitField('Simpan')
    
