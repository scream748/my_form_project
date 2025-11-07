from flask import Flask, render_template, request, jsonify
import requests
import json

app = Flask(__name__) 

GOOGLE_SCRIPT_URL = "https://script.google.com/macros/s/AKfycbxeCbAPyWeluMDi6K4sx0SXP9FB9nYUf0A-7PZwNCwUMeH7olX5o5mK0WKjexiTUi7HWg/exec"

@app.route('/')
def index():
    return render_template('form.html')

@app.route('/submit', methods=['POST'])
def submit():
    try:
        # Получаем данные как JSON
        data = request.get_json()
        
        # Отправляем их на Google Script
        response = requests.post(
            GOOGLE_SCRIPT_URL,
            data=json.dumps(data),
            headers={'Content-Type': 'application/json'}
        )

        # Проверка успешности отправки
        if response.status_code == 200:
            return jsonify({'status': 'ok', 'message': 'Data sent successfully'})
        else:
            return jsonify({'status': 'error', 'message': response.text})

    except Exception as e:
        # Обработка ошибок
        return jsonify({'status': 'error', 'message': str(e)})

if __name__ == '__main__':
    app.run(debug=True)
