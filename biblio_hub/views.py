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
    permission_required = "auth.view_group"
    template_name = "biblio_hub/grupo/lista_grupos.html"
    context_object_name = "groups"
    queryset = Group.objects.prefetch_related(
        "permissions", "user_set").order_by("name")


# class CrearGrupo(GroupBaseMixin, CreateView):
class CrearGrupo(CreateView):
    permission_required = "auth.add_group"
    model = Group
    form_class = fo.FormularioGrupo
    template_name = "biblio_hub/grupo/formulario_grupo.html"
    success_url = reverse_lazy("listado_grupos")


# class ActualizarGrupo(GroupBaseMixin, UpdateView):
class ActualizarGrupo(UpdateView):
    permission_required = "auth.change_group"
    model = Group
    form_class = fo.FormularioGrupo
    template_name = "biblio_hub/grupo/formulario_grupo.html"
    success_url = reverse_lazy("listado_grupos")


# class DetalleGrupo(GroupBaseMixin, DetailView):
class DetalleGrupo(DetailView):
    permission_required = "auth.view_group"
    model = Group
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
    permission_required = "auth.delete_group"
    model = Group
    template_name = 'biblio_hub/grupo/eliminar_grupo.html'
    success_url = reverse_lazy("listado_grupos")


class ListadoPaises(LoginRequiredMixin, PermissionRequiredMixin, ListView):
    permission_required = 'biblio_hub.view_pais'
    model = mo.Pais
    template_name = 'biblio_hub/pais/lista_paises.html'


class CrearPais(LoginRequiredMixin, PermissionRequiredMixin, CreateView):
    permission_required = 'biblio_hub.add_pais'
    model = mo.Pais
    form_class = fo.FormularioPais
    template_name = 'biblio_hub/pais/formulario_pais.html'
    success_url = 'listado_paises'


class ActualizarPais(LoginRequiredMixin, PermissionRequiredMixin, UpdateView):
    permission_required = 'biblio_hub.change_pais'
    model = mo.Pais
    form_class = fo.FormularioPais
    template_name = 'biblio_hub/pais/formulario_pais.html'
    success_url = reverse_lazy('listado_paises')


class DetallePais(LoginRequiredMixin, PermissionRequiredMixin, DetailView):
    permission_required = 'biblio_hub.view_pais'
    model = mo.Pais
    template_name = 'biblio_hub/pais/detalle_pais.html'


class EliminarPais(LoginRequiredMixin, PermissionRequiredMixin, DeleteView):
    permission_required = 'biblio_hub.delete_pais'
    model = mo.Pais
    template_name = 'biblio_hub/pais/eliminar_pais.html'
    success_url = reverse_lazy('listado_paises')


class ListadoRegiones(LoginRequiredMixin, PermissionRequiredMixin, ListView):
    permission_required = 'biblio_hub.view_region'
    model = mo.Region
    template_name = 'biblio_hub/region/lista_regiones.html'


class CrearRegion(LoginRequiredMixin, PermissionRequiredMixin, CreateView):
    permission_required = 'biblio_hub.add_region'
    model = mo.Region
    form_class = fo.FormularioRegion
    template_name = 'biblio_hub/region/formulario_region.html'
    success_url = 'listado_regiones'


class ActualizarRegion(LoginRequiredMixin, PermissionRequiredMixin, UpdateView):
    permission_required = 'biblio_hub.change_region'
    model = mo.Region
    form_class = fo.FormularioRegion
    template_name = 'biblio_hub/region/formulario_region.html'
    success_url = reverse_lazy('listado_regiones')


class DetalleRegion(LoginRequiredMixin, PermissionRequiredMixin, DetailView):
    permission_required = 'biblio_hub.view_region'
    model = mo.Region
    template_name = 'biblio_hub/region/detalle_region.html'


class EliminarRegion(LoginRequiredMixin, PermissionRequiredMixin, DeleteView):
    permission_required = 'biblio_hub.delete_region'
    model = mo.Region
    template_name = 'biblio_hub/region/eliminar_region.html'
    success_url = reverse_lazy('listado_regiones')


class ListadoProvincias(LoginRequiredMixin, PermissionRequiredMixin, ListView):
    permission_required = 'biblio_hub.view_provincia'
    model = mo.Provincia
    template_name = 'biblio_hub/provincia/lista_provincias.html'


class CrearProvincia(LoginRequiredMixin, PermissionRequiredMixin, CreateView):
    permission_required = 'biblio_hub.add_provincia'
    model = mo.Provincia
    form_class = fo.FormularioProvincia
    template_name = 'biblio_hub/provincia/formulario_provincia.html'
    success_url = 'listado_provincias'


class ActualizarProvincia(LoginRequiredMixin, PermissionRequiredMixin, UpdateView):
    permission_required = 'biblio_hub.change_provincia'
    model = mo.Provincia
    form_class = fo.FormularioProvincia
    template_name = 'biblio_hub/provincia/formulario_provincia.html'
    success_url = reverse_lazy('listado_provincias')


class DetalleProvincia(LoginRequiredMixin, PermissionRequiredMixin, DetailView):
    permission_required = 'biblio_hub.view_provincia'
    model = mo.Provincia
    template_name = 'biblio_hub/provincia/detalle_provincia.html'


class EliminarProvincia(LoginRequiredMixin, DeleteView):
    permission_required = 'biblio_hub.delete_provincia'
    model = mo.Provincia
    template_name = 'biblio_hub/provincia/eliminar_provincia.html'
    success_url = reverse_lazy('listado_provincias')


class ListadoComunas(LoginRequiredMixin, PermissionRequiredMixin, ListView):
    permission_required = 'biblio_hub.view_comuna'
    model = mo.Comuna
    template_name = 'biblio_hub/comuna/lista_comunas.html'


class CrearComuna(LoginRequiredMixin, PermissionRequiredMixin, CreateView):
    permission_required = 'biblio_hub.add_comuna'
    model = mo.Comuna
    form_class = fo.FormularioComuna
    template_name = 'biblio_hub/comuna/formulario_comuna.html'
    success_url = 'listado_comunas'


class ActualizarComuna(LoginRequiredMixin, PermissionRequiredMixin, UpdateView):
    permission_required = 'biblio_hub.change_comuna'
    model = mo.Comuna
    form_class = fo.FormularioComuna
    template_name = 'biblio_hub/comuna/formulario_comuna.html'
    success_url = reverse_lazy('listado_comunas')


class DetalleComuna(LoginRequiredMixin, PermissionRequiredMixin, DetailView):
    permission_required = 'biblio_hub.view_comuna'
    model = mo.Comuna
    template_name = 'biblio_hub/comuna/detalle_comuna.html'


class EliminarComuna(LoginRequiredMixin, PermissionRequiredMixin, DeleteView):
    permission_required = 'biblio_hub.delete_comuna'
    model = mo.Comuna
    template_name = 'biblio_hub/comuna/eliminar_comuna.html'
    success_url = reverse_lazy('listado_comunas')


class ListadoDirecciones(LoginRequiredMixin, PermissionRequiredMixin, ListView):
    permission_required = 'biblio_hub.view_direccion'
    model = mo.Direccion
    template_name = 'biblio_hub/direccion/lista_direcciones.html'


class CrearDireccion(LoginRequiredMixin, PermissionRequiredMixin, CreateView):
    permission_required = 'biblio_hub.add_direccion'
    model = mo.Direccion
    form_class = fo.FormularioDireccion
    template_name = 'biblio_hub/direccion/formulario_direccion.html'
    success_url = 'listado_direcciones'


class ActualizarDireccion(LoginRequiredMixin, PermissionRequiredMixin, UpdateView):
    permission_required = 'biblio_hub.change_direccion'
    model = mo.Direccion
    form_class = fo.FormularioDireccion
    template_name = 'biblio_hub/direccion/formulario_direccion.html'
    success_url = reverse_lazy('listado_direcciones')


class DetalleDireccion(LoginRequiredMixin, PermissionRequiredMixin, DetailView):
    permission_required = 'biblio_hub.view_direccion'
    model = mo.Direccion
    template_name = 'biblio_hub/direccion/detalle_direccion.html'


class EliminarDireccion(LoginRequiredMixin, DeleteView):
    permission_required = 'biblio_hub.delete_direccion'
    model = mo.Direccion
    template_name = 'biblio_hub/direccion/eliminar_direccion.html'
    success_url = reverse_lazy('listado_direcciones')


class ListadoBibliotecas(LoginRequiredMixin, PermissionRequiredMixin, ListView):
    permission_required = 'biblio_hub.view_biblioteca'
    model = mo.Biblioteca
    template_name = 'biblio_hub/biblioteca/lista_bibliotecas.html'


class CrearBiblioteca(LoginRequiredMixin, PermissionRequiredMixin, CreateView):
    permission_required = 'biblio_hub.add_biblioteca'
    model = mo.Biblioteca
    form_class = fo.FormularioBiblioteca
    template_name = 'biblio_hub/biblioteca/formulario_biblioteca.html'
    success_url = 'listado_bibliotecas'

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


class ActualizarBiblioteca(LoginRequiredMixin, PermissionRequiredMixin, UpdateView):
    permission_required = 'biblio_hub.change_biblioteca'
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


class DetalleBiblioteca(LoginRequiredMixin, PermissionRequiredMixin, DetailView):
    permission_required = 'biblio_hub.view_biblioteca'
    model = mo.Biblioteca
    template_name = 'biblio_hub/biblioteca/detalle_biblioteca.html'


class EliminarBiblioteca(LoginRequiredMixin, PermissionRequiredMixin, DeleteView):
    permission_required = 'biblio_hub.delete_biblioteca'
    model = mo.Biblioteca
    template_name = 'biblio_hub/biblioteca/eliminar_biblioteca.html'
    success_url = reverse_lazy('listado_bibliotecas')


class ListadoAutores(LoginRequiredMixin, PermissionRequiredMixin, ListView):
    permission_required = 'biblio_hub.view_autor'
    model = mo.Autor
    template_name = 'biblio_hub/autor/lista_autores.html'


class CrearAutor(LoginRequiredMixin, PermissionRequiredMixin,CreateView):
    permission_required = 'biblio_hub.add_autor'
    model = mo.Autor
    form_class = fo.FormularioAutor
    template_name = 'biblio_hub/autor/formulario_autor.html'
    success_url = 'listado_autores'


class ActualizarAutor(LoginRequiredMixin, PermissionRequiredMixin, UpdateView):
    permission_required = 'biblio_hub.change_autor'
    model = mo.Autor
    form_class = fo.FormularioAutor
    template_name = 'biblio_hub/autor/formulario_autor.html'
    success_url = reverse_lazy('listado_autores')


class DetalleAutor(LoginRequiredMixin, PermissionRequiredMixin,DetailView):
    permission_required = 'biblio_hub.view_autor'
    model = mo.Autor
    template_name = 'biblio_hub/autor/detalle_autor.html'


class EliminarAutor(LoginRequiredMixin, PermissionRequiredMixin, DeleteView):
    permission_required = 'biblio_hub.delete_autor'
    model = mo.Autor
    template_name = 'biblio_hub/autor/eliminar_autor.html'
    success_url = reverse_lazy('listado_autores')


class ListadoCategorias(LoginRequiredMixin, PermissionRequiredMixin, ListView):
    permission_required = 'biblio_hub.view_genero'
    model = mo.Genero
    template_name = 'biblio_hub/categoria/lista_categorias.html'


class CrearCategoria(LoginRequiredMixin, PermissionRequiredMixin, CreateView):
    permission_required = 'biblio_hub.add_genero'
    model = mo.Genero
    form_class = fo.GeneroForm
    template_name = 'biblio_hub/categoria/formulario_categoria.html'
    success_url = 'listado_categorias'


class ActualizarCategoria(LoginRequiredMixin, PermissionRequiredMixin, UpdateView):
    permission_required = 'biblio_hub.change_genero'
    model = mo.Genero
    form_class = fo.GeneroForm
    template_name = 'biblio_hub/categoria/formulario_categoria.html'
    success_url = reverse_lazy('listado_categorias')


class DetalleCategoria(LoginRequiredMixin, PermissionRequiredMixin, DetailView):
    permission_required = 'biblio_hub.view_genero'
    model = mo.Genero
    template_name = 'biblio_hub/categoria/detalle_categoria.html'


class EliminarCategoria(LoginRequiredMixin, PermissionRequiredMixin, DeleteView):
    permission_required = 'biblio_hub.delete_genero'
    model = mo.Genero
    template_name = 'biblio_hub/categoria/eliminar_categoria.html'
    success_url = reverse_lazy('listado_categorias')


class ListadoSubCategorias(LoginRequiredMixin, PermissionRequiredMixin, ListView):
    permission_required = 'biblio_hub.view_subgenero'
    model = mo.SubGenero
    template_name = 'biblio_hub/subcategoria/lista_subcategorias.html'


class CrearSubCategoria(LoginRequiredMixin, PermissionRequiredMixin, CreateView):
    permission_required = 'biblio_hub.add_subgenero'
    model = mo.SubGenero
    form_class = fo.SubGeneroForm
    template_name = 'biblio_hub/subcategoria/formulario_subcategoria.html'
    success_url = 'listado_subcategorias'


class ActualizarSubCategoria(LoginRequiredMixin, PermissionRequiredMixin, UpdateView):
    permission_required = 'biblio_hub.change_subgenero'
    model = mo.SubGenero
    form_class = fo.SubGeneroForm
    template_name = 'biblio_hub/subcategoria/formulario_subcategoria.html'
    success_url = reverse_lazy('listado_subcategorias')


class DetalleSubCategoria(LoginRequiredMixin, PermissionRequiredMixin, DetailView):
    permission_required = 'biblio_hub.view_subgenero'
    model = mo.SubGenero
    template_name = 'biblio_hub/subcategoria/detalle_subcategoria.html'


class EliminarSubCategoria(LoginRequiredMixin, PermissionRequiredMixin, DeleteView):
    permission_required = 'biblio_hub.delete_subgenero'
    model = mo.SubGenero
    template_name = 'biblio_hub/subcategoria/eliminar_subcategoria.html'
    success_url = reverse_lazy('listado_subcategorias')


class ListadoLibros(LoginRequiredMixin, PermissionRequiredMixin, ListView):
    permission_required = 'biblio_hub.view_libro'
    model = mo.Libro
    template_name = 'biblio_hub/libro/lista_libros.html'


class CrearLibro(LoginRequiredMixin, PermissionRequiredMixin, CreateView):
    permission_required = 'biblio_hub.add_libro'
    form_class = fo.LibroForm
    model = mo.Libro
    template_name = 'biblio_hub/libro/formulario_libro.html'
    success_url = 'listado_libros'


class ActualizarLibro(LoginRequiredMixin, PermissionRequiredMixin, UpdateView):
    permission_required = 'biblio_hub.change_libro'
    form_class = fo.LibroForm
    model = mo.Libro
    template_name = 'biblio_hub/libro/formulario_libro.html'
    success_url = reverse_lazy('listado_libros')


class DetalleLibro(LoginRequiredMixin, PermissionRequiredMixin, DetailView):
    permission_required = 'biblio_hub.view_libro'
    model = mo.Libro
    template_name = 'biblio_hub/libro/detalle_libro.html'


class EliminarLibro(LoginRequiredMixin, PermissionRequiredMixin, DeleteView):
    permission_required = 'biblio_hub.delete_libro'
    model = mo.Libro
    template_name = 'biblio_hub/libro/eliminar_libro.html'
    success_url = reverse_lazy('listado_libros')