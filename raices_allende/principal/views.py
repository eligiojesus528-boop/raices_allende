from django.shortcuts import render
from django.contrib.contenttypes.models import ContentType
from .models import LugarTuristico, Gastronomia, Tradicion, Artesania, CulturaAficion, Galeria, Resena

def inicio(request):
    return render(request, 'principal/index.html')

def lugares(request):
    id_lugar = request.GET.get('id_lugar')
    busqueda = request.GET.get("buscar","")
    lista = LugarTuristico.objects.all()
    if busqueda:
        lista = lista.filter(nombre__icontains = busqueda)
    galeria = Galeria.objects.filter(seccion='lugares')
    if id_lugar:
        galeria = galeria.filter(elemento_id = int(id_lugar))

    if request.method == "POST":
        id_post = request.POST.get("id_elemento")
        elemento = LugarTuristico.objects.get(id=id_post)
        nombre = request.POST.get("nombre")
        correo = request.POST.get("correo")
        calificacion = int(request.POST.get("calificacion"))
        resena_texto = request.POST.get("resena_texto")
        tipo_contenido = ContentType.objects.get_for_model(elemento)
        Resena.objects.create(
            content_type = tipo_contenido,
            object_id = elemento.id,
            nombre = nombre,
            correo = correo,
            calificacion = calificacion,
            resena_texto = resena_texto
        )

    contexto = {
        "titulo": "Lugares",
        "elementos": lista,
        "galeria_seccion": galeria,
        "id_lugar": id_lugar
    }
    return render(request, 'principal/lugares.html', contexto)

def gastronomia(request):
    id_elemento = request.GET.get('id_elemento')
    lista = Gastronomia.objects.all()
    galeria = Galeria.objects.filter(seccion='gastronomia')
    if id_elemento:
        galeria = galeria.filter(elemento_id = int(id_elemento))

    if request.method == "POST":
        id_post = request.POST.get("id_elemento")
        elemento = Gastronomia.objects.get(id=id_post)
        nombre = request.POST.get("nombre")
        correo = request.POST.get("correo")
        calificacion = int(request.POST.get("calificacion"))
        resena_texto = request.POST.get("resena_texto")
        tipo_contenido = ContentType.objects.get_for_model(elemento)
        Resena.objects.create(
            content_type = tipo_contenido,
            object_id = elemento.id,
            nombre = nombre,
            correo = correo,
            calificacion = calificacion,
            resena_texto = resena_texto
        )

    contexto = {
        "titulo": "Gastronomía",
        "elementos": lista,
        "galeria_seccion": galeria,
        "id_elemento": id_elemento
    }
    return render(request, 'principal/gastronomia.html', contexto)

def tradiciones(request):
    id_elemento = request.GET.get('id_elemento')
    lista = Tradicion.objects.all()
    galeria = Galeria.objects.filter(seccion='tradiciones')
    if id_elemento:
        galeria = galeria.filter(elemento_id = int(id_elemento))

    if request.method == "POST":
        id_post = request.POST.get("id_elemento")
        elemento = Tradicion.objects.get(id=id_post)
        nombre = request.POST.get("nombre")
        correo = request.POST.get("correo")
        calificacion = int(request.POST.get("calificacion"))
        resena_texto = request.POST.get("resena_texto")
        tipo_contenido = ContentType.objects.get_for_model(elemento)
        Resena.objects.create(
            content_type = tipo_contenido,
            object_id = elemento.id,
            nombre = nombre,
            correo = correo,
            calificacion = calificacion,
            resena_texto = resena_texto
        )

    contexto = {
        "titulo": "Tradiciones",
        "elementos": lista,
        "galeria_seccion": galeria,
        "id_elemento": id_elemento
    }
    return render(request, 'principal/tradiciones.html', contexto)

def artesanias(request):
    id_elemento = request.GET.get('id_elemento')
    lista = CulturaAficion.objects.all()
    galeria = Galeria.objects.filter(seccion='artesanias')
    if id_elemento:
        galeria = galeria.filter(elemento_id = int(id_elemento))

    if request.method == "POST":
        id_post = request.POST.get("id_elemento")
        elemento = CulturaAficion.objects.get(id=id_post)
        nombre = request.POST.get("nombre")
        correo = request.POST.get("correo")
        calificacion = int(request.POST.get("calificacion"))
        resena_texto = request.POST.get("resena_texto")
        tipo_contenido = ContentType.objects.get_for_model(elemento)
        Resena.objects.create(
            content_type = tipo_contenido,
            object_id = elemento.id,
            nombre = nombre,
            correo = correo,
            calificacion = calificacion,
            resena_texto = resena_texto
        )

    contexto = {
        "titulo": "Artesanías",
        "elementos": lista,
        "galeria_seccion": galeria,
        "id_elemento": id_elemento
    }
    return render(request, 'principal/artesanias.html', contexto)

def cultura(request):
    id_elemento = request.GET.get('id_elemento')
    lista = CulturaAficion.objects.all()
    galeria = Galeria.objects.filter(seccion='cultura')
    if id_elemento:
        galeria = galeria.filter(elemento_id = int(id_elemento))

    contexto = {
        "titulo": "Cultura y Aficiones",
        "elementos": lista,
        "galeria_seccion": galeria,
        "id_elemento": id_elemento
    }
    return render(request, 'principal/cultura.html', contexto)

def contacto(request):
    return render(request, 'principal/contacto.html')

def historia(request):
    return render(request, 'principal/historia.html')