from flask import Blueprint, jsonify

upload_bp = Blueprint(
    "upload",
    __name__,
)


@upload_bp.route("/")
def status():

    return jsonify(
        {
            "status": "Upload API Ready"
        }
    )