from flask import Blueprint, render_template

from app.services.request_service import get_all_requests

dashboard_bp = Blueprint("dashboard", __name__)


@dashboard_bp.route("/")
def dashboard():
    requests = get_all_requests()

    total = len(requests)

    abertas = sum(
        1 for item in requests
        if item["status"] == "Aberta"
    )

    andamento = sum(
        1 for item in requests
        if item["status"] == "Em andamento"
    )

    concluidas = sum(
        1 for item in requests
        if item["status"] == "Concluída"
    )

    prioridade_baixa = sum(
        1 for item in requests
        if item["priority"] == "Baixa"
    )

    prioridade_media = sum(
        1 for item in requests
        if item["priority"] == "Média"
    )

    prioridade_alta = sum(
        1 for item in requests
        if item["priority"] == "Alta"
    )

    percentual_concluidas = (
        round((concluidas / total) * 100)
        if total > 0 else 0
    )

    return render_template(
        "dashboard.html",
        total=total,
        abertas=abertas,
        andamento=andamento,
        concluidas=concluidas,
        requests=requests,
        prioridade_baixa=prioridade_baixa,
        prioridade_media=prioridade_media,
        prioridade_alta=prioridade_alta,
        percentual_concluidas=percentual_concluidas
    )


@dashboard_bp.route("/solicitacoes")
def solicitacoes():
    requests = get_all_requests()

    return render_template(
        "requests.html",
        requests=requests
    )
