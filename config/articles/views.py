import json
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt

from .models import Article


def welcome(request):
    return JsonResponse({"message": "Добро пожаловать в сервис публикаций"})


def article_list(request):
    if request.method != 'GET':
        return JsonResponse({"error": "Метод не разрешён"}, status=405)

    articles = Article.objects.all().values(
        "id", "title", "content", "created_at", "updated_at"
    )
    return JsonResponse(list(articles), safe=False)


@csrf_exempt
def article_create(request):
    if request.method != 'POST':
        return JsonResponse({"error": "Метод не разрешён"}, status=405)

    try:
        data = json.loads(request.body)
    except json.JSONDecodeError:
        return JsonResponse({"error": "Некорректный JSON"}, status=400)

    title = data.get("title")
    content = data.get("content")

    if not title or not content:
        return JsonResponse(
            {"error": "Поля title и content обязательны"},
            status=400
        )

    article = Article.objects.create(
        title=title,
        content=content
    )

    return JsonResponse({
        "id": article.id,
        "title": article.title,
        "content": article.content,
        "created_at": article.created_at,
        "updated_at": article.updated_at
    }, status=201)


@csrf_exempt
def article_edit(request, id):
    if request.method not in ['PUT', 'PATCH']:
        return JsonResponse({"error": "Метод не разрешён"}, status=405)

    try:
        article = Article.objects.get(id=id)
    except Article.DoesNotExist:
        return JsonResponse({"error": "Статья не найдена"}, status=404)

    try:
        data = json.loads(request.body)
    except json.JSONDecodeError:
        return JsonResponse({"error": "Некорректный JSON"}, status=400)

    if "title" in data:
        article.title = data["title"]
    if "content" in data:
        article.content = data["content"]

    article.save()

    return JsonResponse({
        "id": article.id,
        "title": article.title,
        "content": article.content,
        "created_at": article.created_at,
        "updated_at": article.updated_at
    })
