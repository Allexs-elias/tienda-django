from django.contrib import admin
from .models import Perfil, Categoria, Producto, Pedido, DetallePedido

admin.site.register(Perfil)
admin.site.register(Categoria)
admin.site.register(Producto)
admin.site.register(Pedido)
admin.site.register(DetallePedido)


# Register your models here.
