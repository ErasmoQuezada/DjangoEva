from django.shortcuts import render, get_object_or_404
from django.http import Http404
from .models import Producto, Categoria

def pagina_principal(request):
    """Vista para la página principal que muestra todos los productos"""
    productos = Producto.objects.filter(activo=True).order_by('-fecha_creacion')
    categorias = Categoria.objects.all().order_by('nombre')
    
    context = {
        'productos': productos,
        'categorias': categorias,
        'titulo': 'Tienda de Ropa y Accesorios'
    }
    return render(request, 'miAppEcommerce/pagina_principal.html', context)

def productos_por_categoria(request, categoria_id):
    """Vista para mostrar productos de una categoría específica"""
    categoria = get_object_or_404(Categoria, id=categoria_id)
    productos = Producto.objects.filter(categoria=categoria, activo=True).order_by('-fecha_creacion')
    categorias = Categoria.objects.all().order_by('nombre')
    
    context = {
        'productos': productos,
        'categoria': categoria,
        'categorias': categorias,
        'titulo': f'Productos de {categoria.nombre}'
    }
    return render(request, 'miAppEcommerce/productos_por_categoria.html', context)

def detalle_producto(request, producto_id):
    """Vista para mostrar el detalle de un producto específico"""
    producto = get_object_or_404(Producto, id=producto_id, activo=True)
    categorias = Categoria.objects.all().order_by('nombre')
    
    context = {
        'producto': producto,
        'categorias': categorias,
        'titulo': f'Detalle de {producto.nombre}'
    }
    return render(request, 'miAppEcommerce/detalle_producto.html', context)
