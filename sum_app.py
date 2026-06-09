from flask import Flask, render_template_string, request, jsonify

app = Flask(__name__)

# HTML template with inline CSS
HTML_TEMPLATE = """
<!DOCTYPE html>
<html lang="ar" dir="rtl">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>تطبيق جمع الأرقام</title>
    <style>
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }
        
        body {
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            min-height: 100vh;
            display: flex;
            justify-content: center;
            align-items: center;
            padding: 20px;
        }
        
        .container {
            background: white;
            border-radius: 20px;
            box-shadow: 0 20px 60px rgba(0, 0, 0, 0.3);
            padding: 40px;
            max-width: 500px;
            width: 100%;
        }
        
        h1 {
            text-align: center;
            color: #333;
            margin-bottom: 30px;
            font-size: 28px;
        }
        
        .input-group {
            margin-bottom: 20px;
        }
        
        label {
            display: block;
            margin-bottom: 8px;
            color: #555;
            font-weight: 600;
            font-size: 16px;
        }
        
        input[type="number"] {
            width: 100%;
            padding: 12px 15px;
            border: 2px solid #e0e0e0;
            border-radius: 8px;
            font-size: 16px;
            transition: border-color 0.3s;
        }
        
        input[type="number"]:focus {
            outline: none;
            border-color: #667eea;
            box-shadow: 0 0 0 3px rgba(102, 126, 234, 0.1);
        }
        
        button {
            width: 100%;
            padding: 14px;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            border: none;
            border-radius: 8px;
            font-size: 16px;
            font-weight: 600;
            cursor: pointer;
            transition: transform 0.2s, box-shadow 0.2s;
            margin-top: 10px;
        }
        
        button:hover {
            transform: translateY(-2px);
            box-shadow: 0 10px 20px rgba(102, 126, 234, 0.3);
        }
        
        button:active {
            transform: translateY(0);
        }
        
        .result-box {
            margin-top: 30px;
            padding: 20px;
            background: #f8f9fa;
            border-radius: 8px;
            border-left: 4px solid #667eea;
            display: none;
        }
        
        .result-box.show {
            display: block;
            animation: slideIn 0.3s ease-out;
        }
        
        @keyframes slideIn {
            from {
                opacity: 0;
                transform: translateY(-10px);
            }
            to {
                opacity: 1;
                transform: translateY(0);
            }
        }
        
        .result-label {
            color: #666;
            font-size: 14px;
            margin-bottom: 8px;
        }
        
        .result-value {
            font-size: 32px;
            font-weight: 700;
            color: #667eea;
        }
        
        .error {
            color: #e74c3c;
            font-size: 14px;
            margin-top: 10px;
            display: none;
        }
        
        .error.show {
            display: block;
        }
        
        .footer {
            text-align: center;
            margin-top: 30px;
            color: #999;
            font-size: 12px;
        }
    </style>
</head>
<body>
    <div class="container">
        <h1>🧮 تطبيق جمع الأرقام</h1>
        
        <div class="input-group">
            <label for="num1">الرقم الأول:</label>
            <input type="number" id="num1" placeholder="أدخل الرقم الأول" step="any">
        </div>
        
        <div class="input-group">
            <label for="num2">الرقم الثاني:</label>
            <input type="number" id="num2" placeholder="أدخل الرقم الثاني" step="any">
        </div>
        
        <button onclick="addNumbers()">جمع الأرقام</button>
        
        <div class="error" id="error"></div>
        
        <div class="result-box" id="result">
            <div class="result-label">النتيجة:</div>
            <div class="result-value" id="resultValue">0</div>
        </div>
        
        <div class="footer">
            <p>تطبيق بسيط لجمع رقمين - مبني بـ Flask و Python</p>
        </div>
    </div>
    
    <script>
        function addNumbers() {
            const num1 = document.getElementById('num1').value;
            const num2 = document.getElementById('num2').value;
            const errorDiv = document.getElementById('error');
            const resultDiv = document.getElementById('result');
            
            // Clear previous error
            errorDiv.classList.remove('show');
            errorDiv.textContent = '';
            
            // Validate input
            if (num1 === '' || num2 === '') {
                errorDiv.textContent = '⚠️ الرجاء إدخال كلا الرقمين';
                errorDiv.classList.add('show');
                resultDiv.classList.remove('show');
                return;
            }
            
            // Send request to server
            fetch('/add', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify({
                    num1: parseFloat(num1),
                    num2: parseFloat(num2)
                })
            })
            .then(response => response.json())
            .then(data => {
                if (data.success) {
                    document.getElementById('resultValue').textContent = data.result;
                    resultDiv.classList.add('show');
                } else {
                    errorDiv.textContent = '❌ ' + data.error;
                    errorDiv.classList.add('show');
                    resultDiv.classList.remove('show');
                }
            })
            .catch(error => {
                errorDiv.textContent = '❌ حدث خطأ في الاتصال';
                errorDiv.classList.add('show');
                resultDiv.classList.remove('show');
            });
        }
        
        // Allow Enter key to submit
        document.getElementById('num1').addEventListener('keypress', function(e) {
            if (e.key === 'Enter') addNumbers();
        });
        document.getElementById('num2').addEventListener('keypress', function(e) {
            if (e.key === 'Enter') addNumbers();
        });
    </script>
</body>
</html>
"""

@app.route('/')
def index():
    return render_template_string(HTML_TEMPLATE)

@app.route('/add', methods=['POST'])
def add():
    try:
        data = request.get_json()
        num1 = float(data.get('num1', 0))
        num2 = float(data.get('num2', 0))
        result = num1 + num2
        return jsonify({'success': True, 'result': result})
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8080, debug=False)
