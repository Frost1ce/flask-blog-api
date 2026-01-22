#/users route - supports pagination

from flask import Blueprint,jsonify,request
from app.models import User
from app import db

user_bp=Blueprint("user_bp",__name__)

@user_bp.route("/",methods=["GET"])
def get_users():

    page=request.args.get("page",1,type=int)
    limit=request.args.get("limit",5,type=int)

    query=User.query.paginate(page=page,per_page=limit,error_out=False)
    users=[{"id":u.id,"name":u.name,"role":u.role} for u in query.items]

    return jsonify({
        "users":users,
        "page":page,
        "limit":limit,
        "total_users":query.total,
        "total_pages":query.pages
    })