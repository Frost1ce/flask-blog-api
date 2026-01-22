# JWT

import jwt
from functools import wraps
from flask import jsonify,request,current_app
from app.models import User

def generate_token(user_id):

    payload={"user_id":user_id}
    token=jwt.encode(payload,current_app.config["SECRET_KEY"],algorithm="HS256")
    return token

def decode_token(token):

    try:
        payload=jwt.decode(token,current_app.config["SECRET_KEY"],algorithms=["HS256"])
        return payload["user_id"]

    except jwt.ExpiredSignatureError:
        return None

    except jwt.InvalidTokenError:
        return None

def token_required(f):
    @wraps(f)

    def decorated(*args,**kwargs):
        token=request.headers.get("Authorization")

        if not token:
            return jsonify({"Error":"Missing Token"}),401

        if token.startswith("Bearer"):
            token=token.split(" ")[1]

        user_id=decode_token(token)

        if not user_id:
            return jsonify({"Error":"Invalid or Expired Token"}),401

        user=User.query.get(user_id)

        if not user:
            return jsonify({"Error":"User not found"}),404

        request.user=user #Attach user not request
        return f(*args,**kwargs)

    return decorated

