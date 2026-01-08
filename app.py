from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/')
def index():
    return 'Привет, мир!'

@app.route('/contacts', methods=['GET'])
def contacts():
    with open('templates/contacts.html', encoding='utf-8') as f:
        page_html = f.read()
    return page_html, {'Content-Type': 'text/html'}

@app.route('/submit', methods=['POST'])
def submit():
    data = request.form.to_dict()
    print(data)
    return 'Данные успешно отправлены'

if __name__ == '__main__':
    app.run(debug=True)