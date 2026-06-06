from django.shortcuts import render
from django.http import HttpResponse, JsonResponse
from django.views.decorators.csrf import csrf_exempt

def home(request):
    return render(request, 'pages/home.html')
    
def testpage(request):
    return HttpResponse('hello world')

def greet(request):
    name = request.GET.get('name', 'Guest')
    return HttpResponse(f'Hello, {name}!')

@csrf_exempt
def submit_data(request):
    if request.method == 'POST':
        # Retrieve message from POST parameters
        message = request.POST.get('message', 'No message sent')
        return JsonResponse({
            'status': 'success',
            'received_message': message
        })
    return JsonResponse({
        'status': 'error',
        'message': 'Only POST requests are allowed.'
    }, status=405)

@csrf_exempt
def submit_dynamic(request, item_id):
    if request.method == 'POST':
        action = request.POST.get('action', 'none')
        return JsonResponse({
            'status': 'success',
            'item_id': item_id,
            'action_performed': action
        })
    return JsonResponse({
        'status': 'error',
        'message': 'Only POST requests are allowed.'
    }, status=405)

def rapid_dev(request):
    return render(request, 'pages/rapid_dev.html')

from .models import SecurityLog
from django.shortcuts import redirect

def secure_dev(request):
    logs = SecurityLog.objects.all().order_by('-timestamp')
    return render(request, 'pages/secure.html', {'logs': logs})

@csrf_exempt
def add_security_log(request):
    if request.method == 'POST':
        title = request.POST.get('title', 'Unknown Security Check')
        severity = request.POST.get('severity', 'INFO')
        SecurityLog.objects.create(title=title, severity=severity)
        return redirect('secure_dev')
    
    from django.http import HttpResponseNotAllowed
    return HttpResponseNotAllowed(['POST'])
