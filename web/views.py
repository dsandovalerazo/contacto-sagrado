from django.shortcuts import render
from django.http import JsonResponse
from django.views.decorators.http import require_POST
from django.views.decorators.csrf import csrf_exempt


def index(request):
    """Página principal - Contacto Sagrado."""
    return render(request, 'index.html')


@require_POST
def contacto(request):
    """Recibe el formulario de contacto."""
    nombre = request.POST.get('nombre', '').strip()
    correo = request.POST.get('correo', '').strip()
    mensaje = request.POST.get('mensaje', '').strip()

    if nombre and correo and mensaje:
        # Aquí podrías guardar en BD o enviar email
        print(f"Nuevo mensaje de {nombre} ({correo}): {mensaje}")
        return JsonResponse({
            'status': 'ok',
            'message': 'Mensaje enviado correctamente.'
        })

    return JsonResponse({
        'status': 'error',
        'message': 'Por favor completa todos los campos.'
    }, status=400)