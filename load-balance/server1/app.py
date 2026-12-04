from flask import Flask, render_template_string, request

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def home():
    message = request.form.get('message', '')
    return render_template_string("""
<!doctype html>
<html lang="th">
<head>
    <meta charset="utf-8">
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <title>Load Balancer</title>
</head>
<body>
    <h1>ส่งข้อความผ่าน Load Balancer</h1>
    <form method="post">
        <label for="message">ข้อความ</label>
        <input id="message" name="message" type="text" required autofocus>
        <button type="submit">ส่ง</button>
    </form>
    {% if submitted %}
    <p>ข้อความที่ส่ง: {{ message }}</p>
    <p>{{ server_response }}</p>
    {% endif %}
</body>
</html>
""", message=message, submitted=request.method == 'POST',
        server_response="I'm Docker Server 1")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=9000)