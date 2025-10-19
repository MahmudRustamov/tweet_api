from django.http import HttpResponse
from rest_framework.status import HTTP_200_OK


def accounts_view(request):
    return HttpResponse('My name is Mahmud')
