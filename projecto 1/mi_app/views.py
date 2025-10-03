from django.shortcuts import render

def inscripcion(request):
    contexto = {}
    if request.method == 'POST':
        alumno = request.POST.get('alumno')
        asignatura = request.POST.get('asignatura')
        email = request.POST.get('email')
        contexto = {
            'alumno': alumno,
            'asignatura': asignatura,
            'email': email,
            'enviado': True
        }
        request.session['alumno'] = alumno
        request.session['asignatura'] = asignatura
    else:
        contexto['enviado'] = False
    return render(request, 'inscripcion.html', contexto)
def herramientas(request):
    lista_herramientas = [
        {'nombre': 'vs code', 'descripción': 'Herramienta de programación que utilizamos y nos facilita la programación'},
        {'nombre': 'django', 'descripción': 'Framework web de código abierto escrito en Python que permite el desarrollo rápido y eficiente de aplicaciones web, incluyendo la gestión de usuarios'},
        {'nombre': 'navegador', 'descripción': 'Nos permite ver mediante el localhost la página web dinámica'},
        {'nombre': 'terminal', 'descripción': 'Nos permite ejecutar comandos para realizar varias tareas'}
    ]

    return render(request, 'herramientas.html', {
        'herramientas': lista_herramientas
    })
def resumen(request):
    alumno = request.session.get('alumno', 'N/A')
    asignatura = request.session.get('asignatura', 'N/A')
    return render(request, 'resumen.html', {'alumno': alumno, 'asignatura': asignatura})
def home(request):
    return render(request, 'home.html')
def calculadora(request):
    resultado = None
    if request.method == 'POST':
        a = int(request.POST.get('a', 0))
        b = int(request.POST.get('b', 0))
        op = request.POST.get('op')
        if op == 'suma':
            resultado = a + b
        elif op == 'resta':
            resultado = a - b
        elif op == 'multi':
            resultado = a * b
        elif op == 'div' and b != 0:
            resultado = a / b
    return render(request, 'calculadora.html', {'resultado': resultado})

