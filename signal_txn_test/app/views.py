from django.db import transaction
from django.http import JsonResponse
from .models import Main, Log

def test_signal(request):
    try:
        with transaction.atomic():
            Main.objects.create(name="InsideTxn")
            raise Exception("Forcing rollback!")
    except:
        pass
    
    logs = list(Log.objects.values_list("message", flat=True))
    return JsonResponse({"logs": logs})
