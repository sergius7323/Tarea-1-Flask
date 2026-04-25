from flask import Flask, jsonify, render_template #type:ignore
from flask_mysqldb import MySQL #type:ignore

app = Flask(__name__)
mysql = MySQL(app)

#Conexion a la BD tienda_db
app.config['MYSQL_HOST'] = "localhost"
app.config['MYSQL_USER'] = "root"
app.config['MYSQL_PASSWORD'] = ""
app.config['MYSQL_DB'] = "tienda_db"

@app.route('/')
def inicio():
    return render_template("index.html")
    #return "Servidor ejecutandose!!! 😎"
    
@app.route('/test')
def test():
    cursor =mysql.connection.cursor()
    sql = "SELECT 1"
    cursor.execute(sql)
    cursor.close()
    return "conexion exitosa!"


#GET
@app.route('/categorias', methods=['GET'])
def listar_categorias():
    cursor = mysql.connection.cursor()
    sql = "select id, nombre from categoria"
    cursor.execute(sql)
    datos = cursor.fetchall()

    categorias = []
    for fila in datos:
        categorias.append(
            {
                "id": fila[0],
                "nombre":fila[1]
            }
        )
    cursor.close()
    return jsonify(categorias)

@app.route('/productos', methods=['GET'])
def lista_productos():
    cursor = mysql.connection.cursor()
    sql = "select id, nombre, precio, stock, categoria_id from producto"
    cursor.execute(sql)
    datos = cursor.fetchall()

    productos = []
    for fila in datos:
        productos.append(
            {
                "id": fila[0],
                "nombre": fila[1],
                "precio": fila[2],
                "stock": fila[3],
                "categoria_id": fila[4]
            }
        )
    cursor.close()
    return jsonify(productos)

@app.route('/productos_categoria', methods=['GET'])
def productos_con_categoria():
    cursor = mysql.connection.cursor()
    sql = "select p.id, p.nombre, p.precio, p.stock, c.nombre from producto p join categoria c on p.categoria_id = c.id"
    cursor.execute(sql)
    datos = cursor.fetchall()

    productos = []
    for filas in datos:
        productos.append({
            "id" : filas[0],
            "nombre": filas[1],
            "precio": filas[2],
            "stock": filas[3],
            "categoria": filas[4]
        })
    cursor.close()
    return jsonify(productos)

@app.route('/productos/categoria/<int:id_categoria>', methods=['GET'])
def productos_por_categoria(id_categoria):
    cursor = mysql.connection.cursor()
    sql = """select p.id, p.nombre, p.precio, p.stock, c.nombre
             from producto p 
             join categoria c on p.categoria_id = c.id
             where c.id = %s"""
    cursor.execute(sql,(id_categoria,))
    datos = cursor.fetchall()

    productos = []
    for filas in datos:
        productos.append(
            {
                "id" : filas[0],
                "nombre": filas[1],
                "precio": filas[2],
                "stock": filas[3],
                "categoria": filas[4]
            }
        )
    cursor.close()
    return jsonify(productos)

@app.route('/productos/mas_caro', methods=['GET'])
def producto_mas_caro():
    cursor = mysql.connection.cursor()
    sql = """SELECT id, nombre, precio, stock, categoria_id
             FROM producto ORDER BY precio DESC LIMIT 1"""
    cursor.execute(sql)
    datos = cursor.fetchone()
    if datos:
        productos = {
            "id": datos[0],
            "nombre": datos[1],
            "precio": datos[2],
            "stock": datos[3],
            "categoria_id": datos[4]
        }
    else:
        datos = {}
    
    cursor.close()
    return jsonify(productos)

@app.route('/productos/poco_stock')
def producto_con_poco_producto():
    cursor = mysql.connection.cursor()
    sql = """SELECT id, nombre, precio, stock, categoria_id
             FROM producto WHERE stock <= 10"""
    cursor.execute(sql)
    datos = cursor.fetchall()

    productos = []
    for fila in datos:
        productos.append(
            {
                "id": fila[0],
                "nombre": fila[1],
                "precio": fila[2],
                "stock": fila[3],
                "categoria_id": fila[4]
            }
        )
    cursor.close()
    return jsonify(productos)

@app.route('/categorias/cantidad_productos', methods=['GET'])
def cantidad_productos_categoria():
    cursor = mysql.connection.cursor()
    sql = """SELECT c.nombre, COUNT(p.id) FROM categoria c 
             JOIN producto p ON c.id = p.categoria_id GROUP BY c.nombre"""
    cursor.execute(sql)
    datos = cursor.fetchall()

    resultados = []
    for fila in datos:
        resultados.append(
            {
            "categoria": fila[0],
            "cantidad": fila[1]
            }
        )
    cursor.close()
    return jsonify(resultados)

if __name__ == '__main__':
    app.run(debug=True)