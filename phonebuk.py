from flask import Flask, request, redirect, url_for, render_template_string

app = Flask(__name__)

# Simpan kontak dalam list of dict
contacts = []

# Template HTML dengan style modern (tanpa file terpisah)
HTML_TEMPLATE = """
<!DOCTYPE html>
<html>
<head>
    <title>📞 My Phonebook</title>
    <style>
        body {
            font-family: 'Segoe UI', sans-serif;
            background: linear-gradient(to right, #f0f4f8, #d9e4f5);
            margin: 0; padding: 0;
        }
        h1 {
            background-color: #4a76a8;
            color: white;
            text-align: center;
            padding: 15px;
            margin: 0;
        }
        form {
            background: white;
            max-width: 600px;
            margin: 20px auto;
            padding: 20px;
            border-radius: 12px;
            box-shadow: 0 2px 10px rgba(0,0,0,0.1);
        }
        input {
            padding: 10px;
            margin: 5px;
            width: 40%;
            border-radius: 6px;
            border: 1px solid #ccc;
        }
        button {
            padding: 10px 15px;
            background-color: #4a76a8;
            color: white;
            border: none;
            border-radius: 6px;
            cursor: pointer;
        }
        button:hover {
            background-color: #365b87;
        }
        table {
            width: 80%;
            margin: 20px auto;
            border-collapse: collapse;
            background: white;
            border-radius: 12px;
            box-shadow: 0 2px 10px rgba(0,0,0,0.1);
        }
        th, td {
            padding: 10px;
            border-bottom: 1px solid #eee;
            text-align: center;
        }
        th {
            background-color: #4a76a8;
            color: white;
        }
        .actions a {
            color: #4a76a8;
            text-decoration: none;
            margin: 0 5px;
            font-weight: bold;
        }
        .actions a:hover {
            color: #f54242;
        }
        .search {
            text-align: center;
            margin: 10px;
        }
    </style>
</head>
<body>
    <h1>📱 Phonebook Web App</h1>

    <div class="search">
        <form method="GET" action="/">
            <input type="text" name="q" placeholder="Cari nama..." value="{{ query }}">
            <button type="submit">Cari</button>
            <a href="/" style="margin-left:10px; text-decoration:none; color:#4a76a8;">Reset</a>
        </form>
    </div>

    <form method="POST" action="/add">
        <input type="text" name="name" placeholder="Nama" required>
        <input type="text" name="phone" placeholder="Nomor HP" required>
        <button type="submit">Tambah Kontak</button>
    </form>

    {% if contacts %}
    <table>
        <tr><th>Nama</th><th>Nomor HP</th><th>Aksi</th></tr>
        {% for c in contacts %}
        <tr>
            <td>{{ c.name }}</td>
            <td>{{ c.phone }}</td>
            <td class="actions">
                <a href="/edit/{{ loop.index0 }}">✏️ Edit</a>
                <a href="/delete/{{ loop.index0 }}">🗑️ Hapus</a>
            </td>
        </tr>
        {% endfor %}
    </table>
    {% else %}
    <p style="text-align:center;">Belum ada kontak tersimpan.</p>
    {% endif %}
</body>
</html>
"""

@app.route("/", methods=["GET"])
def home():
    query = request.args.get("q", "").lower()
    if query:
        filtered = [c for c in contacts if query in c["name"].lower()]
    else:
        filtered = contacts
    return render_template_string(HTML_TEMPLATE, contacts=filtered, query=query)

@app.route("/add", methods=["POST"])
def add_contact():
    name = request.form["name"]
    phone = request.form["phone"]
    contacts.append({"name": name, "phone": phone})
    return redirect(url_for("home"))

@app.route("/delete/<int:index>")
def delete_contact(index):
    if 0 <= index < len(contacts):
        contacts.pop(index)
    return redirect(url_for("home"))

@app.route("/edit/<int:index>", methods=["GET", "POST"])
def edit_contact(index):
    if request.method == "POST":
        contacts[index]["name"] = request.form["name"]
        contacts[index]["phone"] = request.form["phone"]
        return redirect(url_for("home"))

    c = contacts[index]
    return f"""
    <form method="POST" style="max-width:400px;margin:50px auto;">
        <h2>Edit Kontak</h2>
        <input name="name" value="{c['name']}" required><br>
        <input name="phone" value="{c['phone']}" required><br>
        <button type="submit">Simpan</button>
        <a href="/">Batal</a>
    </form>
    """

if __name__ == "__main__":
    app.run(debug=True)
