from flask import Blueprint, jsonify

chat_bp = Blueprint(
    "chat",
    __name__,
)


@chat_bp.route("/")
def status():

    return jsonify(
        {
            "status": "Chat API Ready"
        }
    )