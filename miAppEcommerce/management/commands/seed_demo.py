from django.core.management.base import BaseCommand
from miAppEcommerce.models import Categoria, Producto


class Command(BaseCommand):
    help = 'Crea datos de ejemplo: categorías y productos de ropa y accesorios'

    def handle(self, *args, **options):
        categorias_data = [
            ("Ropa", "Prendas para todas las temporadas"),
            ("Accesorios", "Complementos para tu outfit"),
            ("Calzado", "Zapatos y zapatillas para todas las ocasiones"),
            ("Ofertas", "Productos con descuento"),
        ]

        nombre_to_categoria = {}
        for nombre, descripcion in categorias_data:
            categoria, _ = Categoria.objects.get_or_create(
                nombre=nombre,
                defaults={"descripcion": descripcion},
            )
            nombre_to_categoria[nombre] = categoria

        productos_data = [
            ("Camiseta Básica", 19.99, 50, "Camiseta de algodón 100%", "Ropa"),
            ("Jeans Slim Fit", 39.99, 30, "Jeans de corte slim", "Ropa"),
            ("Gorra Clásica", 14.99, 80, "Gorra ajustable", "Accesorios"),
            ("Mochila Urbana", 49.99, 20, "Mochila resistente al agua", "Accesorios"),
            ("Zapatillas Running", 69.99, 25, "Zapatillas ligeras y cómodas", "Calzado"),
            ("Botas de Cuero", 89.99, 15, "Botas 100% cuero", "Calzado"),
            ("Bufanda de Lana", 24.99, 40, "Bufanda suave para invierno", "Ofertas"),
            ("Cinturón de Piel", 29.99, 35, "Cinturón clásico", "Accesorios"),
        ]

        creados = 0
        for nombre, precio, stock, descripcion, nombre_cat in productos_data:
            categoria = nombre_to_categoria[nombre_cat]
            _, created = Producto.objects.get_or_create(
                nombre=nombre,
                defaults={
                    "precio": precio,
                    "stock": stock,
                    "descripcion": descripcion,
                    "categoria": categoria,
                    "activo": True,
                },
            )
            if created:
                creados += 1

        self.stdout.write(self.style.SUCCESS(
            f"Datos de ejemplo creados/asegurados. Nuevos productos: {creados}"
        ))


