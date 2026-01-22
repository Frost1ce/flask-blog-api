#/secure route RBAC Logic

from app.utils import generate_token,token_required
from flask import Blueprint,jsonify,request
from app.models import User
from app import db

auth_bp=Blueprint("auth_bp",__name__)

@auth_bp.route("/access",methods=["POST"])
def access_control():

    data=request.get_json()
    user_id=data.get("user_id")
    action=data.get("action")

    if not user_id or not action:
        return jsonify({"Error":"Missing user_id or action"}),400

    user=User.query.get(user_id)
    if not user:
        return jsonify({"Error":"User not found"}),404

    #RBAC logic

    if user.role=="admin":
        return jsonify({"Access":"Granted", "user":user.name, "action":action})

    elif user.role == "viewer" and action == "read":
        return jsonify({"Access": "Granted", "user": user.name, "action": action})

    else:
        return jsonify({"Access": "Denied", "reason":"Insufficient permission"}),403

@auth_bp.route("/login",methods=["POST"])
def login():

    data=request.get_json()
    user_id=data.get("user_id")

    user=User.query.get(user_id)

    if not user:
        return jsonify({"Error":"Invalid User ID"}),404

    token=generate_token(user.id)
    return jsonify({"token":token})