from flask import Blueprint, request, jsonify, render_template

from app.services.request_service import (
    create_request,
    get_all_requests,
    update_request,
    delete_request
)

requests_bp = Blueprint("requests", __name__)


@requests_bp.route("/requests", methods=["GET"])
def list_requests():
    requests = get_all_requests()
    return jsonify([dict(item) for item in requests])


@requests_bp.route("/requests", methods=["POST"])
def add_request():
    data = request.get_json(silent=True) or {}

    title = data.get("title")
    requester = data.get("requester")

    if not title or not requester:
        return jsonify({
            "error": "Título e solicitante são obrigatórios."
        }), 400

    request_id = create_request(
        title=title,
        description=data.get("description", ""),
        requester=requester,
        priority=data.get("priority", "Média")
    )

    return jsonify({
        "message": "Solicitação criada com sucesso!",
        "id": request_id
    }), 201


@requests_bp.route("/requests/<int:request_id>", methods=["PUT"])
def edit_request(request_id):
    data = request.get_json(silent=True) or {}

    updated = update_request(
        request_id=request_id,
        status=data.get("status"),
        priority=data.get("priority"),
        responsible=data.get("responsible")
    )

    if not updated:
        return jsonify({
            "error": "Solicitação não encontrada."
        }), 404

    return jsonify({
        "message": "Solicitação atualizada com sucesso!"
    })
@requests_bp.route("/requests/<int:request_id>", methods=["DELETE"])
def remove_request(request_id):
    deleted = delete_request(request_id)

    if not deleted:
        return jsonify({
            "error": "Solicitação não encontrada."
        }), 404

    return jsonify({
        "message": "Solicitação excluída com sucesso!"
    })
