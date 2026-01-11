from flask import Flask, render_template, send_file, request
import os

app = Flask(__name__)

# Главная страница
@app.route('/')
def index():
    return render_template('index.html')

# Страница ЕГЭ
@app.route('/ege')
def ege():
    return render_template('ege.html')

# Страница ОГЭ
@app.route('/oge')
def oge():
    return render_template('oge.html')

# Страница "Прототипы"
@app.route('/prototypes')
def prototypes():
    subject = request.args.get('subject', 'Предмет')
    exam = request.args.get('exam', 'Экзамен')
    return render_template('prototypes.html', subject=subject, exam=exam)

# Страница "Что делать если..."
@app.route('/what_to_do')
def what_to_do():
    subject = request.args.get('subject', 'Предмет')
    exam = request.args.get('exam', 'Экзамен')
    return render_template('what_to_do.html', subject=subject, exam=exam)

# Страница "Теория"
@app.route('/theory')
def theory():
    subject = request.args.get('subject', 'Предмет')
    exam = request.args.get('exam', 'Экзамен')
    return render_template('theory.html', subject=subject, exam=exam)

# Скачивание файлов
@app.route('/download/<filename>')
def download_file(filename):
    file_path = os.path.join('files', filename)
    return send_file(file_path, as_attachment=True)

if __name__ == '__main__':
    app.run(debug=True, port=5000)