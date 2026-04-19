from flask import Flask, jsonify, request
from flask_login import LoginManager, login_user, logout_user, login_required, current_user
import bcrypt

from database import db
from models.Tables import User, Contact

app = Flask(__name__)
login_manager = LoginManager()

app.config["SECRET_KEY"] = "super-secure-secret-key"
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///database.db"

db.init_app(app)
login_manager.init_app(app)


login_manager.login_view = "login"


## ======================
## ROTAS DE AUTENTICAÇÃO
## ======================

@login_manager.user_loader
def load_user(user_id):
    user = User.query.get(user_id)

    return user

@app.route("/login", methods=["POST"])
def login():
    response = request.get_json()
    username = response.get("username")
    password = response.get("password")

    if not username or not password:
        return jsonify({"message": "Dados inválidos. Nome de usuário e senha são obrigatórios!"}), 400
    
    user = User.query.filter_by(username=username).first()

    if not user:
        return jsonify({"message": "Usuário não encontrado"}), 404
    
    if not bcrypt.checkpw(str.encode(password), user.password):
        return jsonify({"message": "Credenciais inválidas!"}), 400
    
    login_user(user)

    return jsonify({"message": "Usuário autenticado com sucesso!"}), 200

@app.route("/logout", methods=["GET"])
@login_required
def logout():
    logout_user()

    return jsonify({"message": "Usuário deslogado com sucesso!"}), 200




## ======================
## ROTAS DE USUÁRIOS
## ======================

@app.route("/user", methods=["POST"])
def create_user():
    response = request.get_json()
    username = response.get("username")
    password = response.get("password")

    if not username or not password:
        return jsonify({"message": "Dados inválidos. Nome de usuário e senha são obrigatórios!"}), 400
    
    hashed = bcrypt.hashpw(str.encode(password), bcrypt.gensalt())

    user = User(username=username, password=hashed)

    db.session.add(user)
    db.session.commit()

    return jsonify({"message": "Usuário criado com sucesso!"}), 201


@app.route("/user", methods=["GET"])
@login_required
def get_users():
    users = User.query.all()

    return jsonify([{"id": user.id, "username": user.username} for user in users])


@app.route("/user/<int:id>", methods=["GET"])
@login_required
def get_specific_user(id):
    user = User.query.get(id)

    if not user:
        return jsonify({"message": "Usuário não encontrado!"}), 404

    return jsonify({"id": id, "username": user.username})


@app.route("/user/<int:id>", methods=["PUT"])
@login_required
def update_user(id):
    response = request.get_json()
    user = User.query.get(id)

    if not response or "password" not in response:
        return jsonify({"message": "Dados inválidos!"}), 400

    if not user:
        return jsonify({"message": "Usuário não encontrado!"}), 404
    
    user.password = bcrypt.hashpw(str.encode(response.get("password")), bcrypt.gensalt())

    db.session.commit()

    return jsonify({"message": "Usuário atualizado com sucesso!"})


@app.route("/user/<int:id>", methods=["DELETE"])
@login_required
def delete_user(id):
    user = User.query.get(id)

    if not user:
        return jsonify({"message": "Usuário não encontrado!"}), 404
    
    db.session.delete(user)
    db.session.commit()

    return jsonify({"message": "Usuário deletado com sucesso!"})



## ======================
## ROTAS DE CONTATOS
## ======================

@app.route("/contacts", methods=["POST"])
@login_required
def create_contact():
    response = request.get_json()
    name = response.get("name")
    email = response.get("email")
    telephone = response.get("telephone")
    favorite = response.get("favorite")

    if not response:
        return jsonify({"message": "Dados inválidos!"}), 400
    
    if not name or not telephone:
        return jsonify({"message": "O nome e o telefone do contato são obrigatórios."}), 400
    
    contact = Contact(name=name, email=email, telephone=telephone, favorite=favorite, user_id=current_user.id)

    db.session.add(contact)
    db.session.commit()

    return jsonify({"message": "Contato criado com sucesso!"}), 201


@app.route("/contacts", methods=["GET"])
@login_required
def get_contacts():
    contacts = Contact.query.all()

    return jsonify([contact.to_dict() for contact in contacts])


@app.route("/contacts/<int:id>", methods=["GET"])
@login_required
def get_specific_contact(id):
    contact = Contact.query.get(id)

    if not contact:
        return jsonify({"message": "Contato não encontrado!"}), 404
    
    return jsonify(contact.to_dict())


@app.route("/contacts/user", methods=["GET"])
@login_required
def get_user_contacts():
    contacts = current_user.contacts

    if not contacts:
        return jsonify({"message": "O usuário não possui nenhum contato cadastrado."}), 404
    
    return jsonify([contact.to_dict() for contact in contacts])


@app.route("/contacts/<int:id>", methods=["PATCH"])
@login_required
def update_contact(id):
    contact = Contact.query.get(id)
    response = request.get_json()

    if not contact:
        return jsonify({"message": "Usuário não encontrado!"}), 404

    if current_user.id != contact.user_id:
        return jsonify({"message": "Você não pode editar um contato de outro usuário!"}), 403

    fields = ["name", "email", "telephone", "favorite"]

    for field in fields:
        if field in response:
            if not response[field]:
                return jsonify({"message": f"O campo {field} não pode estar vazio!"}), 400
            setattr(contact, field, response[field])

    db.session.commit()

    return jsonify({"message": "Contato atualizado com sucesso!"})


@app.route("/contacts/<int:id>", methods=["DELETE"])
@login_required
def delete_contact(id):
    contact = Contact.query.get(id)

    if not contact:
        return jsonify({"message": "Usuário não encontrado!"}), 404
    
    if current_user.id != contact.user_id:
        return jsonify({"message": "Você não pode deletar um contato de outro usuário!"}), 403
    
    db.session.delete(contact)
    db.session.commit()

    return jsonify({"message": "Contato deletado com sucesso!"})


if __name__ == "__main__":
    app.run(debug=True)