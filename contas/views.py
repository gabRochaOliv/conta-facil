import json

from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
from django.views.decorators.csrf import csrf_exempt

from .models import Conta


def conta_para_dict(conta):
    return {
        "id": conta.id,
        "descricao": conta.descricao,
        "valor": conta.valor,
        "vencimento": conta.vencimento,
        "paga": conta.paga,
    }


@csrf_exempt
def contas(request):
    if request.method == "GET":
        lista = []
        for conta in Conta.objects.all().order_by("vencimento"):
            lista.append(conta_para_dict(conta))
        return JsonResponse({"contas": lista})

    if request.method == "POST":
        try:
            dados = json.loads(request.body)
        except json.JSONDecodeError:
            return JsonResponse({"erro": "JSON inválido."}, status=400)

        for campo in ["descricao", "valor", "vencimento"]:
            if not dados.get(campo):
                return JsonResponse(
                    {"erro": f"O campo {campo} é obrigatório."}, status=400
                )

        conta = Conta.objects.create(
            descricao=dados["descricao"],
            valor=dados["valor"],
            vencimento=dados["vencimento"],
        )
        return JsonResponse(conta_para_dict(conta), status=201)

    return JsonResponse({"erro": "Método não permitido."}, status=405)


@csrf_exempt
def conta_detalhe(request, id):
    try:
        conta = Conta.objects.get(id=id)
    except Conta.DoesNotExist:
        return JsonResponse({"erro": "Conta não encontrada."}, status=404)

    if request.method == "GET":
        return JsonResponse(conta_para_dict(conta))

    if request.method == "PUT":
        try:
            dados = json.loads(request.body)
        except json.JSONDecodeError:
            return JsonResponse({"erro": "JSON inválido."}, status=400)

        conta.descricao = dados.get("descricao", conta.descricao)
        conta.valor = dados.get("valor", conta.valor)
        conta.vencimento = dados.get("vencimento", conta.vencimento)
        conta.paga = dados.get("paga", conta.paga)
        conta.save()
        return JsonResponse(conta_para_dict(conta))

    if request.method == "DELETE":
        conta.delete()
        return HttpResponse(status=204)

    return JsonResponse({"erro": "Método não permitido."}, status=405)


def pagina(request):
    return render(request, "contas/index.html")
