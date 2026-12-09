from rest_framework import viewsets

from . import models as mo
from . import serializer as ser


class PaisViewSet(viewsets.ModelViewSet):
    queryset = mo.Pais.objects.all()
    serializer_class = ser.PaisSerializer


class RegionViewSet(viewsets.ModelViewSet):
    queryset = mo.Region.objects.all()
    serializer_class = ser.RegionSerializer


class ProvinciaViewSet(viewsets.ModelViewSet):
    queryset = mo.Provincia.objects.all()
    serializer_class = ser.ProvinciaSerializer


class ComunaViewSet(viewsets.ModelViewSet):
    queryset = mo.Comuna.objects.all()
    serializer_class = ser.ComunaSerializer


class DireccionViewSet(viewsets.ModelViewSet):
    queryset = mo.Direccion.objects.all()
    serializer_class = ser.DireccionSerializer


class BibliotecaViewSet(viewsets.ModelViewSet):
    queryset = mo.Biblioteca.objects.all()
    serializer_class = ser.BibliotecaSerializer


class AutorViewSet(viewsets.ModelViewSet):
    queryset = mo.Autor.objects.all()
    serializer_class = ser.AutorSerializer


class GeneroViewSet(viewsets.ModelViewSet):
    queryset = mo.Genero.objects.all()
    serializer_class = ser.GeneroSerializer


class SubGeneroViewSet(viewsets.ModelViewSet):
    queryset = mo.SubGenero.objects.all()
    serializer_class = ser.SubGeneroSerializer


class EditorialViewSet(viewsets.ModelViewSet):
    queryset = mo.Editorial.objects.all()
    serializer_class = ser.EditorialSerializer


class IdiomaViewSet(viewsets.ModelViewSet):
    queryset = mo.Idioma.objects.all()
    serializer_class = ser.IdiomaSerializer


class EdicionViewSet(viewsets.ModelViewSet):
    queryset = mo.Edicion.objects.all()
    serializer_class = ser.EdicionSerializer


class LibroViewSet(viewsets.ModelViewSet):
    queryset = mo.Libro.objects.all()
    serializer_class = ser.LibroSerializer


class EstadoViewSet(viewsets.ModelViewSet):
    queryset = mo.Estado.objects.all()
    serializer_class = ser.EstadoSerializer


class UbicacionViewSet(viewsets.ModelViewSet):
    queryset = mo.Ubicacion.objects.all()
    serializer_class = ser.UbicacionSerializer


class InventarioViewSet(viewsets.ModelViewSet):
    queryset = mo.Inventario.objects.all()
    serializer_class = ser.InventarioSerializer


class UsuarioViewSet(viewsets.ModelViewSet):
    queryset = mo.Usuario.objects.all()
    serializer_class = ser.UsuarioSerializer


class PrestamoViewSet(viewsets.ModelViewSet):
    queryset = mo.Prestamo.objects.all()
    serializer_class = ser.PrestamoSerializer
