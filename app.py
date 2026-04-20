from flask import Flask, render_template, request, redirect, url_for, render_template_string
import sqlite3
import os

app = Flask(__name__)

def get_db_connection():
    conn = sqlite3.connect(os.path.join(os.path.dirname(__file__), 'flowers_store.db'))
    conn.row_factory = sqlite3.Row
    return conn

@app.route('/')
def index():
    conn = get_db_connection()
    flowers = conn.execute('SELECT f.*, c.name as category_name FROM Flowers f JOIN Categories c ON f.category_id = c.id').fetchall()
    categories = conn.execute('SELECT * FROM Categories').fetchall()
    conn.close()
    return render_template('index.html', flowers=flowers, categories=categories)

@app.route('/add_category', methods=['GET', 'POST'])
def add_category():
    if request.method == 'POST':
        name = request.form['name']
        conn = get_db_connection()
        conn.execute('INSERT INTO Categories (name) VALUES (?)', (name,))
        conn.commit()
        conn.close()
        return redirect(url_for('index'))
    html = '''
    <!DOCTYPE html>
    <html lang="en">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>Add Category - Atiwut-Flower</title>
        <script src="https://cdn.tailwindcss.com"></script>
    </head>
    <body class="bg-purple-100 min-h-screen">
        <div class="container mx-auto p-4">
            <h1 class="text-3xl font-bold text-purple-800 mb-4">Add Category</h1>
            <form method="post" class="bg-white p-6 rounded-lg shadow-md">
                <div class="mb-4">
                    <label for="name" class="block text-purple-700">Category Name</label>
                    <input type="text" id="name" name="name" required class="w-full p-2 border border-purple-300 rounded">
                </div>
                <button type="submit" class="bg-orange-500 text-white px-4 py-2 rounded hover:bg-orange-600">Add Category</button>
            </form>
            <a href="/" class="mt-4 inline-block bg-purple-600 text-white px-4 py-2 rounded hover:bg-purple-700">Back to Home</a>
        </div>
    </body>
    </html>
    '''
    return render_template_string(html)

@app.route('/edit_category/<int:id>', methods=['GET', 'POST'])
def edit_category(id):
    conn = get_db_connection()
    category = conn.execute('SELECT * FROM Categories WHERE id = ?', (id,)).fetchone()
    if request.method == 'POST':
        name = request.form['name']
        conn.execute('UPDATE Categories SET name = ? WHERE id = ?', (name, id))
        conn.commit()
        conn.close()
        return redirect(url_for('index'))
    conn.close()
    html = f'''
    <!DOCTYPE html>
    <html lang="en">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>Edit Category - Atiwut-Flower</title>
        <script src="https://cdn.tailwindcss.com"></script>
    </head>
    <body class="bg-purple-100 min-h-screen">
        <div class="container mx-auto p-4">
            <h1 class="text-3xl font-bold text-purple-800 mb-4">Edit Category</h1>
            <form method="post" class="bg-white p-6 rounded-lg shadow-md">
                <div class="mb-4">
                    <label for="name" class="block text-purple-700">Category Name</label>
                    <input type="text" id="name" name="name" value="{category['name']}" required class="w-full p-2 border border-purple-300 rounded">
                </div>
                <button type="submit" class="bg-orange-500 text-white px-4 py-2 rounded hover:bg-orange-600">Update Category</button>
            </form>
            <a href="/" class="mt-4 inline-block bg-purple-600 text-white px-4 py-2 rounded hover:bg-purple-700">Back to Home</a>
        </div>
    </body>
    </html>
    '''
    return render_template_string(html)

@app.route('/delete_category/<int:id>')
def delete_category(id):
    conn = get_db_connection()
    conn.execute('DELETE FROM Categories WHERE id = ?', (id,))
    conn.commit()
    conn.close()
    return redirect(url_for('index'))

@app.route('/add_flower', methods=['GET', 'POST'])
def add_flower():
    conn = get_db_connection()
    categories = conn.execute('SELECT * FROM Categories').fetchall()
    if request.method == 'POST':
        name = request.form['name']
        category_id = request.form['category_id']
        price = request.form['price']
        description = request.form['description']
        conn.execute('INSERT INTO Flowers (name, category_id, price, description) VALUES (?, ?, ?, ?)', (name, category_id, price, description))
        conn.commit()
        conn.close()
        return redirect(url_for('index'))
    conn.close()
    options = ''.join([f'<option value="{c["id"]}">{c["name"]}</option>' for c in categories])
    html = f'''
    <!DOCTYPE html>
    <html lang="en">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>Add Flower - Atiwut-Flower</title>
        <script src="https://cdn.tailwindcss.com"></script>
    </head>
    <body class="bg-purple-100 min-h-screen">
        <div class="container mx-auto p-4">
            <h1 class="text-3xl font-bold text-purple-800 mb-4">Add Flower</h1>
            <form method="post" class="bg-white p-6 rounded-lg shadow-md">
                <div class="mb-4">
                    <label for="name" class="block text-purple-700">Flower Name</label>
                    <input type="text" id="name" name="name" required class="w-full p-2 border border-purple-300 rounded">
                </div>
                <div class="mb-4">
                    <label for="category_id" class="block text-purple-700">Category</label>
                    <select id="category_id" name="category_id" required class="w-full p-2 border border-purple-300 rounded">
                        {options}
                    </select>
                </div>
                <div class="mb-4">
                    <label for="price" class="block text-purple-700">Price</label>
                    <input type="number" step="0.01" id="price" name="price" required class="w-full p-2 border border-purple-300 rounded">
                </div>
                <div class="mb-4">
                    <label for="description" class="block text-purple-700">Description</label>
                    <textarea id="description" name="description" class="w-full p-2 border border-purple-300 rounded"></textarea>
                </div>
                <button type="submit" class="bg-orange-500 text-white px-4 py-2 rounded hover:bg-orange-600">Add Flower</button>
            </form>
            <a href="/" class="mt-4 inline-block bg-purple-600 text-white px-4 py-2 rounded hover:bg-purple-700">Back to Home</a>
        </div>
    </body>
    </html>
    '''
    return render_template_string(html)

@app.route('/edit_flower/<int:id>', methods=['GET', 'POST'])
def edit_flower(id):
    conn = get_db_connection()
    flower = conn.execute('SELECT * FROM Flowers WHERE id = ?', (id,)).fetchone()
    categories = conn.execute('SELECT * FROM Categories').fetchall()
    if request.method == 'POST':
        name = request.form['name']
        category_id = request.form['category_id']
        price = request.form['price']
        description = request.form['description']
        conn.execute('UPDATE Flowers SET name = ?, category_id = ?, price = ?, description = ? WHERE id = ?', (name, category_id, price, description, id))
        conn.commit()
        conn.close()
        return redirect(url_for('index'))
    conn.close()
    options = ''.join([f'<option value="{c["id"]}" {"selected" if c["id"] == flower["category_id"] else ""}>{c["name"]}</option>' for c in categories])
    html = f'''
    <!DOCTYPE html>
    <html lang="en">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>Edit Flower - Atiwut-Flower</title>
        <script src="https://cdn.tailwindcss.com"></script>
    </head>
    <body class="bg-purple-100 min-h-screen">
        <div class="container mx-auto p-4">
            <h1 class="text-3xl font-bold text-purple-800 mb-4">Edit Flower</h1>
            <form method="post" class="bg-white p-6 rounded-lg shadow-md">
                <div class="mb-4">
                    <label for="name" class="block text-purple-700">Flower Name</label>
                    <input type="text" id="name" name="name" value="{flower['name']}" required class="w-full p-2 border border-purple-300 rounded">
                </div>
                <div class="mb-4">
                    <label for="category_id" class="block text-purple-700">Category</label>
                    <select id="category_id" name="category_id" required class="w-full p-2 border border-purple-300 rounded">
                        {options}
                    </select>
                </div>
                <div class="mb-4">
                    <label for="price" class="block text-purple-700">Price</label>
                    <input type="number" step="0.01" id="price" name="price" value="{flower['price']}" required class="w-full p-2 border border-purple-300 rounded">
                </div>
                <div class="mb-4">
                    <label for="description" class="block text-purple-700">Description</label>
                    <textarea id="description" name="description" class="w-full p-2 border border-purple-300 rounded">{flower['description']}</textarea>
                </div>
                <button type="submit" class="bg-orange-500 text-white px-4 py-2 rounded hover:bg-orange-600">Update Flower</button>
            </form>
            <a href="/" class="mt-4 inline-block bg-purple-600 text-white px-4 py-2 rounded hover:bg-purple-700">Back to Home</a>
        </div>
    </body>
    </html>
    '''
    return render_template_string(html)

@app.route('/delete_flower/<int:id>')
def delete_flower(id):
    conn = get_db_connection()
    conn.execute('DELETE FROM Flowers WHERE id = ?', (id,))
    conn.commit()
    conn.close()
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True)