from django.urls import path, include
from rest_framework import routers
from biblio_hub import views, view_sets

enrutador = routers.DefaultRouter()

enrutador.register(r'paises', view_sets.PaisViewSet)
enrutador.register(r'regiones', view_sets.RegionViewSet)
enrutador.register(r'provincias', view_sets.ProvinciaViewSet)
enrutador.register(r'comunas', view_sets.ComunaViewSet)
enrutador.register(r'direcciones', view_sets.DireccionViewSet)
enrutador.register(r'bibliotecas', view_sets.BibliotecaViewSet)
enrutador.register(r'autores', view_sets.AutorViewSet)
enrutador.register(r'generos', view_sets.GeneroViewSet)
enrutador.register(r'subgeneros', view_sets.SubGeneroViewSet)
enrutador.register(r'editoriales', view_sets.EditorialViewSet)
enrutador.register(r'idiomas', view_sets.IdiomaViewSet)
enrutador.register(r'ediciones', view_sets.EdicionViewSet)
enrutador.register(r'libros', view_sets.LibroViewSet)
enrutador.register(r'estados', view_sets.EstadoViewSet)
enrutador.register(r'ubicaciones', view_sets.UbicacionViewSet)
enrutador.register(r'inventarios', view_sets.InventarioViewSet)
enrutador.register(r'usuarios', view_sets.UsuarioViewSet)
enrutador.register(r'prestamos', view_sets.PrestamoViewSet)

urlpatterns = [
    path('', include(enrutador.urls)),

    path('inicio', views.inicio, name='inicio'),

    path('gestion/parametros', 
         views.VistaParametros.as_view(), name='parametros'),

    path('grupo/listado_grupos', 
         views.ListadoGrupos.as_view(), name='listado_grupos'),
    path('grupo/crear_grupo', 
         views.CrearGrupo.as_view(), name='crear_grupo'),
    path('grupo/<int:pk>/actualizar_grupo', 
         views.ActualizarGrupo.as_view(), name='actualizar_grupo'),
    path('grupo/<int:pk>/detalle_grupo/', 
         views.DetalleGrupo.as_view(), name='detalle_grupo'),
    path('grupo/<int:pk>/eliminar_grupo/', 
         views.EliminarGrupo.as_view(), name='group_delete'),

    path('pais/listado_paises',
         views.ListadoPaises.as_view(), name='listado_paises'),
    path('pais/crear_pais',
         views.CrearPais.as_view(), name='crear_pais'),
    path('pais/<int:pk>/actualizar_pais',
         views.ActualizarPais.as_view(), name='actualizar_pais'),
    path('pais/<int:pk>/detalle_pais',
         views.DetallePais.as_view(), name='detalle_pais'),
    path('pais/<int:pk>/eliminar_pais',
         views.EliminarPais.as_view(), name='eliminar_pais'),

    path('region/listado_regiones',
         views.ListadoRegiones.as_view(), name='listado_regiones'),
    path('region/crear_region',
         views.CrearRegion.as_view(), name='crear_region'),
    path('region/<int:pk>/actualizar_region',
         views.ActualizarRegion.as_view(), name='actualizar_region'),
    path('region/<int:pk>/detalle_region',
         views.DetalleRegion.as_view(), name='detalle_region'),
    path('region/<int:pk>/eliminar_region',
         views.EliminarRegion.as_view(), name='eliminar_region'),

    path('provincia/listado_provincias',
         views.ListadoProvincias.as_view(), name='listado_provincias'),
    path('provincia/crear_provincia',
         views.CrearProvincia.as_view(), name='crear_provincia'),
    path('provincia/<int:pk>/actualizar_provincia',
         views.ActualizarProvincia.as_view(), name='actualizar_provincia'),
    path('provincia/<int:pk>/detalle_provincia',
         views.DetalleProvincia.as_view(), name='detalle_provincia'),
    path('provincia/<int:pk>/eliminar_provincia',
         views.EliminarProvincia.as_view(), name='eliminar_provincia'),

    path('comuna/listado_comunas',
         views.ListadoComunas.as_view(), name='listado_comunas'),
    path('comuna/crear_comuna',
         views.CrearComuna.as_view(), name='crear_comuna'),
    path('comuna/<int:pk>/actualizar_comuna',
         views.ActualizarComuna.as_view(), name='actualizar_comuna'),
    path('comuna/<int:pk>/detalle_comuna',
         views.DetalleComuna.as_view(), name='detalle_comuna'),
    path('comuna/<int:pk>/eliminar_comuna',
         views.EliminarComuna.as_view(), name='eliminar_comuna'),

    path('direccion/listado_direcciones',
         views.ListadoDirecciones.as_view(), name='listado_direcciones'),
    path('direccion/crear_direccion',
         views.CrearDireccion.as_view(), name='crear_direccion'),
    path('direccion/<int:pk>/actualizar_direccion',
         views.ActualizarDireccion.as_view(), name='actualizar_direccion'),
    path('direccion/<int:pk>/detalle_direccion',
         views.DetalleDireccion.as_view(), name='detalle_direccion'),
    path('direccion/<int:pk>/eliminar_direccion',
         views.EliminarDireccion.as_view(), name='eliminar_direccion'),

    path('biblioteca/listado_bibliotecas',
         views.ListadoBibliotecas.as_view(), name='listado_bibliotecas'),
    path('biblioteca/crear_biblioteca',
         views.CrearBiblioteca.as_view(), name='crear_biblioteca'),
    path('biblioteca/<int:pk>/actualizar_biblioteca',
         views.ActualizarBiblioteca.as_view(), name='actualizar_biblioteca'),
    path('biblioteca/<int:pk>/detalle_biblioteca',
         views.DetalleBiblioteca.as_view(), name='detalle_biblioteca'),
    path('biblioteca/<int:pk>/eliminar_biblioteca',
         views.EliminarBiblioteca.as_view(), name='eliminar_biblioteca'),

    path('autor/listado_autores',
         views.ListadoAutores.as_view(), name='listado_autores'),
    path('autor/crear_autor',
         views.CrearAutor.as_view(), name='crear_autor'),
    path('autor/<int:pk>/actualizar_autor',
         views.ActualizarAutor.as_view(), name='actualizar_autor'),
    path('autor/<int:pk>/detalle_autor',
         views.DetalleAutor.as_view(), name='detalle_autor'),
    path('autor/<int:pk>/eliminar_autor',
         views.EliminarAutor.as_view(), name='eliminar_autor'),

    path('categoria/listado_categorias',
         views.ListadoCategorias.as_view(), name='listado_categorias'),
    path('categoria/crear_categoria',
         views.CrearCategoria.as_view(), name='crear_categoria'),
    path('categoria/<int:pk>/actualizar_categoria',
         views.ActualizarCategoria.as_view(), name='actualizar_categoria'),
    path('categoria/<int:pk>/detalle_categoria',
         views.DetalleLibro.as_view(), name='detalle_categoria'),
    path('categoria/<int:pk>/eliminar_categoria',
         views.EliminarLibro.as_view(), name='eliminar_categoria'),

    path('subcategoria/listado_subcategorias',
         views.ListadoSubCategorias.as_view(), name='listado_subcategorias'),
    path('subcategoria/crear_subcategoria',
         views.CrearSubCategoria.as_view(), name='crear_subcategoria'),
    path('subcategoria/<int:pk>/actualizar_subcategoria',
         views.ActualizarSubCategoria.as_view(), name='actualizar_subcategoria'),
    path('subcategoria/<int:pk>/detalle_subcategoria',
         views.DetalleSubCategoria.as_view(), name='detalle_subcategoria'),
    path('subcategoria/<int:pk>/eliminar_subcategoria',
         views.EliminarSubCategoria.as_view(), name='eliminar_subcategoria'),

    path('editorial/listado_editoriales',
         views.ListadoEditoriales.as_view(), name='listado_editoriales'),
    path('editorial/crear_editorial',
         views.CrearEditorial.as_view(), name='crear_editorial'),
    path('editorial/<int:pk>/actualizar_editorial',
         views.ActualizarEditorial.as_view(), name='actualizar_editorial'),
    path('editorial/<int:pk>/detalle_editorial',
         views.DetalleEditorial.as_view(), name='detalle_editorial'),
    path('editorial/<int:pk>/eliminar_editorial',
         views.EliminarEditorial.as_view(), name='eliminar_editorial'),

    path('libro/listado_libros',
         views.ListadoLibros.as_view(), name='listado_libros'),
    path('libro/crear_libro', views.CrearLibro.as_view(), name='crear_libro'),
    path('libro/<int:pk>/actualizar_libro',
         views.ActualizarLibro.as_view(), name='actualizar_libro'),
    path('libro/<int:pk>/detalle_libro',
         views.DetalleLibro.as_view(), name='detalle_libro'),
    path('libro/<int:pk>/eliminar_libro',
         views.EliminarLibro.as_view(), name='eliminar_libro'),

    path('inventario/listado_inventarios',
         views.ListadoInventarios.as_view(), name='listado_inventarios'),
    path('inventario/crear_inventario',
         views.CrearInventario.as_view(), name='crear_inventario'),
    path('inventario/<int:pk>/actualizar_inventario',
         views.ActualizarInventario.as_view(), name='actualizar_inventario'),
    path('inventario/<int:pk>/detalle_inventario',
         views.DetalleInventario.as_view(), name='detalle_inventario'),
    path('inventario/<int:pk>/eliminar_inventario',
         views.EliminarInventario.as_view(), name='eliminar_inventario'),
]
