from django.http import HttpResponse


def user(request,userid):
    return HttpResponse(f"This is user {userid}")
