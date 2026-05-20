from flask import Flask, render_template, request
from flask_wtf import FlaskForm
from wtforms import StringField, SubmitField
from wtforms.validators import DataRequired

app = Flask(__name__)
app.config['SECRET_KEY'] = 'your_secret_key_here'

class NameForm( FlaskForm ):
  name = StringField('Name', validators=[DataRequired()])
  submit = SubmitField('Submit')

@app.route('/')
def hello():
  return render_template('base.html')

@app.route('/name', methods=['GET', 'POST'])
def name():
  name = None
  form = NameForm( )
  if form.validate_on_submit():
    name = form.name.data
    form.name.data = ''
  return render_template('name.html', name=name, form=form)


@app.route('/greet/<name>')
def greet(name):
  return render_template('base.html', name=name)

@app.errorhandler(404)
def page_not_found(e):
  return render_template('404.html'), 404

if __name__ == '__main__':
  app.run(debug=True)

