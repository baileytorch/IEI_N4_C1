from django.db import transaction
from django.db.models import Prefetch
from django.shortcuts import render
from django.urls import reverse_lazy
from django.contrib.auth.models import Group
from django.contrib.auth.decorators import login_required
from django.contrib.auth.mixins import LoginRequiredMixin, PermissionRequiredMixin
# from rest_framework.authentication import SessionAuthentication
from django.views.generic import ListView, CreateView, UpdateView, DetailView, DeleteView

from . import models as mo
from . import forms as fo


@login_required
def bienvenida(request):
    return render(request, 'inicio.html')


class GroupBaseMixin(LoginRequiredMixin, PermissionRequiredMixin):
    model = Group
    context_object_name = "group"


# class ListadoGrupos(GroupBaseMixin, ListView):
class ListadoGrupos(ListView):
    # permission_required = "auth.view_group"
    template_name = "biblio_hub/grupo/lista_grupos.html"
    context_object_name = "groups"
    queryset = Group.objects.prefetch_related(
        "permissions", "user_set").order_by("name")


# class CrearGrupo(GroupBaseMixin, CreateView):
class CrearGrupo(CreateView):
    # permission_required = "auth.add_group"
    form_class = fo.FormularioGrupo
    template_name = "biblio_hub/grupo/formulario_grupo.html"
    success_url = reverse_lazy("listado_grupos")


# class ActualizarGrupo(GroupBaseMixin, UpdateView):
class ActualizarGrupo(UpdateView):
    # permission_required = "auth.change_group"
    form_class = fo.FormularioGrupo
    template_name = "biblio_hub/grupo/formulario_grupo.html"
    success_url = reverse_lazy("listado_grupos")


# class DetalleGrupo(GroupBaseMixin, DetailView):
class DetalleGrupo(DetailView):
    # permission_required = "auth.view_group"
    template_name = "biblio_hub/grupo/detalle_grupo.html"
    queryset = Group.objects.prefetch_related(
        "permissions__content_type",
        Prefetch(
            "user_set",
            queryset=mo.Usuario.objects.select_related(
                "biblioteca").order_by("last_name"),
        ),
    )


# class EliminarGrupo(GroupBaseMixin, DeleteView):
class EliminarGrupo(DeleteView):
    # permission_required = "auth.delete_group"
    template_name = 'biblio_hub/grupo/eliminar_grupo.html'
    success_url = reverse_lazy("listado_grupos")


class ListadoPaises(ListView):
    model = mo.Pais
    template_name = 'biblio_hub/pais/lista_paises.html'


# class CrearPais(LoginRequiredMixin, CreateView):
class CrearPais(CreateView):
    model = mo.Pais
    form_class = fo.FormularioPais
    template_name = 'biblio_hub/pais/formulario_pais.html'
    success_url = reverse_lazy('listado_paises')


# class ActualizarPais(LoginRequiredMixin, UpdateView):
class ActualizarPais(UpdateView):
    model = mo.Pais
    form_class = fo.FormularioPais
    template_name = 'biblio_hub/pais/formulario_pais.html'
    success_url = reverse_lazy('listado_paises')


class DetallePais(DetailView):
    model = mo.Pais
    template_name = 'biblio_hub/pais/detalle_pais.html'


# class EliminarPais(LoginRequiredMixin, DeleteView):
class EliminarPais(DeleteView):
    model = mo.Pais
    template_name = 'biblio_hub/pais/eliminar_pais.html'
    success_url = reverse_lazy('listado_paises')


class ListadoRegiones(ListView):
    model = mo.Region
    template_name = 'biblio_hub/region/lista_regiones.html'


# class CrearRegion(LoginRequiredMixin, CreateView):
class CrearRegion(CreateView):
    model = mo.Region
    form_class = fo.FormularioRegion
    template_name = 'biblio_hub/region/formulario_region.html'
    success_url = reverse_lazy('listado_regiones')


# class ActualizarRegion(LoginRequiredMixin, UpdateView):
class ActualizarRegion(UpdateView):
    model = mo.Region
    form_class = fo.FormularioRegion
    template_name = 'biblio_hub/region/formulario_region.html'
    success_url = reverse_lazy('listado_regiones')


class DetalleRegion(DetailView):
    model = mo.Region
    template_name = 'biblio_hub/region/detalle_region.html'


# class EliminarRegion(LoginRequiredMixin, DeleteView):
class EliminarRegion(DeleteView):
    model = mo.Region
    template_name = 'biblio_hub/region/eliminar_region.html'
    success_url = reverse_lazy('listado_regiones')


class ListadoProvincias(ListView):
    model = mo.Provincia
    template_name = 'biblio_hub/provincia/lista_provincias.html'


# class CrearProvincia(LoginRequiredMixin, CreateView):
class CrearProvincia(CreateView):
    model = mo.Provincia
    form_class = fo.FormularioProvincia
    template_name = 'biblio_hub/provincia/formulario_provincia.html'
    success_url = reverse_lazy('listado_provincias')


# class ActualizarProvincia(LoginRequiredMixin, UpdateView):
class ActualizarProvincia(UpdateView):
    model = mo.Provincia
    form_class = fo.FormularioProvincia
    template_name = 'biblio_hub/provincia/formulario_provincia.html'
    success_url = reverse_lazy('listado_provincias')


class DetalleProvincia(DetailView):
    model = mo.Provincia
    template_name = 'biblio_hub/provincia/detalle_provincia.html'


# class EliminarProvincia(LoginRequiredMixin, DeleteView):
class EliminarProvincia(DeleteView):
    model = mo.Provincia
    template_name = 'biblio_hub/provincia/eliminar_provincia.html'
    success_url = reverse_lazy('listado_provincias')


class ListadoComunas(ListView):
    model = mo.Comuna
    template_name = 'biblio_hub/comuna/lista_comunas.html'


# class CrearComuna(LoginRequiredMixin, CreateView):
class CrearComuna(CreateView):
    model = mo.Comuna
    form_class = fo.FormularioComuna
    template_name = 'biblio_hub/comuna/formulario_comuna.html'
    success_url = reverse_lazy('listado_comunas')


# class ActualizarComuna(LoginRequiredMixin, UpdateView):
class ActualizarComuna(UpdateView):
    model = mo.Comuna
    form_class = fo.FormularioComuna
    template_name = 'biblio_hub/comuna/formulario_comuna.html'
    success_url = reverse_lazy('listado_comunas')


class DetalleComuna(DetailView):
    model = mo.Comuna
    template_name = 'biblio_hub/comuna/detalle_comuna.html'


# class EliminarComuna(LoginRequiredMixin, DeleteView):
class EliminarComuna(DeleteView):
    model = mo.Comuna
    template_name = 'biblio_hub/comuna/eliminar_comuna.html'
    success_url = reverse_lazy('listado_comunas')


class ListadoDirecciones(ListView):
    model = mo.Direccion
    template_name = 'biblio_hub/direccion/lista_direcciones.html'


# class CrearDireccion(LoginRequiredMixin, CreateView):
class CrearDireccion(CreateView):
    model = mo.Direccion
    form_class = fo.FormularioDireccion
    template_name = 'biblio_hub/direccion/formulario_direccion.html'
    success_url = reverse_lazy('listado_direcciones')


# class ActualizarDireccion(LoginRequiredMixin, UpdateView):
class ActualizarDireccion(UpdateView):
    model = mo.Direccion
    form_class = fo.FormularioDireccion
    template_name = 'biblio_hub/direccion/formulario_direccion.html'
    success_url = reverse_lazy('listado_direcciones')


class DetalleDireccion(DetailView):
    model = mo.Direccion
    template_name = 'biblio_hub/direccion/detalle_direccion.html'


# class EliminarDireccion(LoginRequiredMixin, DeleteView):
class EliminarDireccion(DeleteView):
    model = mo.Direccion
    template_name = 'biblio_hub/direccion/eliminar_direccion.html'
    success_url = reverse_lazy('listado_direcciones')


class ListadoBibliotecas(ListView):
    model = mo.Biblioteca
    template_name = 'biblio_hub/biblioteca/lista_bibliotecas.html'


class CrearBiblioteca(CreateView):
    model = mo.Biblioteca
    form_class = fo.FormularioBiblioteca
    template_name = 'biblio_hub/biblioteca/formulario_biblioteca.html'
    success_url = reverse_lazy('listado_bibliotecas')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        if self.request.POST:
            context['direccion_form'] = fo.FormularioDireccion(
                self.request.POST, prefix='dir')
        else:
            context['direccion_form'] = fo.FormularioDireccion(prefix='dir')
        return context

    def form_valid(self, form):
        context = self.get_context_data()
        direccion_form = context['direccion_form']

        if direccion_form.is_valid():
            with transaction.atomic():
                direccion = direccion_form.save()
                form.instance.direccion = direccion
                return super().form_valid(form)
        else:
            return self.render_to_response(self.get_context_data(form=form))


# class ActualizarBiblioteca(LoginRequiredMixin, UpdateView):
class ActualizarBiblioteca(UpdateView):
    model = mo.Biblioteca
    form_class = fo.FormularioBiblioteca
    template_name = 'biblio_hub/biblioteca/formulario_biblioteca.html'
    success_url = reverse_lazy('listado_bibliotecas')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        if self.request.POST:
            context['direccion_form'] = fo.FormularioDireccion(
                self.request.POST,
                instance=self.object.direccion,
                prefix='dir'
            )
        else:
            context['direccion_form'] = fo.FormularioDireccion(
                instance=self.object.direccion,
                prefix='dir'
            )
        return context

    def form_valid(self, form):
        context = self.get_context_data()
        direccion_form = context['direccion_form']

        if direccion_form.is_valid():
            with transaction.atomic():
                direccion_form.save()
                return super().form_valid(form)
        else:
            return self.render_to_response(self.get_context_data(form=form))


class DetalleBiblioteca(DetailView):
    model = mo.Biblioteca
    template_name = 'biblio_hub/biblioteca/detalle_biblioteca.html'


# class EliminarBiblioteca(LoginRequiredMixin, DeleteView):
class EliminarBiblioteca(DeleteView):
    model = mo.Biblioteca
    template_name = 'biblio_hub/biblioteca/eliminar_biblioteca.html'
    success_url = reverse_lazy('listado_bibliotecas')


class ListadoAutores(LoginRequiredMixin,PermissionRequiredMixin,ListView):
    permission_required = "biblio_hub.view_autor"
    model = mo.Autor
    template_name = 'biblio_hub/autor/lista_autores.html'


class CrearAutor(LoginRequiredMixin,PermissionRequiredMixin,CreateView):
    permission_required = "biblio_hub.add_autor"
    model = mo.Autor
    form_class = fo.FormularioAutor
    template_name = 'biblio_hub/autor/formulario_autor.html'
    success_url = reverse_lazy('listado_autores')


class ActualizarAutor(LoginRequiredMixin,PermissionRequiredMixin, UpdateView):
    permission_required = "biblio_hub.change_autor"
    model = mo.Autor
    form_class = fo.FormularioAutor
    template_name = 'biblio_hub/autor/formulario_autor.html'
    success_url = reverse_lazy('listado_autores')


class DetalleAutor(LoginRequiredMixin,PermissionRequiredMixin, UpdateView):
    permission_required = "biblio_hub.view_autor"
    model = mo.Autor
    template_name = 'biblio_hub/autor/detalle_autor.html'


class EliminarAutor(LoginRequiredMixin,PermissionRequiredMixin, UpdateView):
    permission_required = "biblio_hub.delete_autor"
    model = mo.Autor
    template_name = 'biblio_hub/autor/eliminar_autor.html'
    success_url = reverse_lazy('listado_autores')


class ListadoCategorias(ListView):
    model = mo.SubGenero
    template_name = 'biblio_hub/categoria/lista_categorias.html'


class CrearCategoria(CreateView):
    model = mo.SubGenero
    form_class = fo.SubGeneroForm
    template_name = 'biblio_hub/categoria/formulario_categoria.html'
    success_url = reverse_lazy('listado_categorias')


class ActualizarCategoria(UpdateView):
    model = mo.SubGenero
    form_class = fo.SubGeneroForm
    template_name = 'biblio_hub/categoria/formulario_categoria.html'
    success_url = reverse_lazy('listado_categorias')


class ListadoLibros(ListView):
    model = mo.Libro
    template_name = 'biblio_hub/libro/lista_libros.html'


# class CrearLibro(LoginRequiredMixin, CreateView):
class CrearLibro(CreateView):
    form_class = fo.LibroForm
    model = mo.Libro
    template_name = 'biblio_hub/libro/formulario_libro.html'
    success_url = reverse_lazy('listado_libros')


class ActualizarLibro(LoginRequiredMixin, UpdateView):
    form_class = fo.LibroForm
    model = mo.Libro
    template_name = 'biblio_hub/libro/formulario_libro.html'
    success_url = reverse_lazy('listado_libros')


class DetalleLibro(DetailView):
    model = mo.Libro
    template_name = 'biblio_hub/libro/detalle_libro.html'


# class EliminarLibro(LoginRequiredMixin, DeleteView):
class EliminarLibro(DeleteView):
    model = mo.Libro
    template_name = 'biblio_hub/libro/eliminar_libro.html'
    success_url = reverse_lazy('listado_libros')
