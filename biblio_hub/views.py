from django.db import transaction
from django.db.models import Prefetch
from django.shortcuts import render, redirect
from django.urls import reverse_lazy
from django.contrib.auth.models import Group
from django.contrib.auth.decorators import login_required
from django.contrib.auth.mixins import LoginRequiredMixin, PermissionRequiredMixin
from django.views.generic import ListView, CreateView, UpdateView, DetailView, DeleteView, TemplateView

from . import models as mo
from . import forms as fo


def bienvenida(request):
    return render(request, 'bienvenida.html')


@login_required
def inicio(request):
    return render(request, 'inicio.html')


class GroupBaseMixin(LoginRequiredMixin, PermissionRequiredMixin):
    model = Group
    context_object_name = "group"


class ListadoGrupos(GroupBaseMixin, ListView):
    permission_required = "auth.view_group"
    template_name = "biblio_hub/grupo/lista_grupos.html"
    context_object_name = "groups"
    queryset = Group.objects.prefetch_related(
        "permissions", "user_set").order_by("name")


class CrearGrupo(GroupBaseMixin, CreateView):
    permission_required = "auth.add_group"
    model = Group
    form_class = fo.FormularioGrupo
    template_name = "biblio_hub/grupo/formulario_grupo.html"
    success_url = reverse_lazy("listado_grupos")


class ActualizarGrupo(GroupBaseMixin, UpdateView):
    permission_required = "auth.change_group"
    model = Group
    form_class = fo.FormularioGrupo
    template_name = "biblio_hub/grupo/formulario_grupo.html"
    success_url = reverse_lazy("listado_grupos")


class DetalleGrupo(GroupBaseMixin, DetailView):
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


class EliminarGrupo(GroupBaseMixin, DeleteView):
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
    object: mo.Biblioteca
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


class ListadoAutores(ListView):
    model = mo.Autor
    template_name = 'biblio_hub/autor/lista_autores.html'


class CrearAutor(LoginRequiredMixin, PermissionRequiredMixin, CreateView):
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


class DetalleAutor(LoginRequiredMixin, PermissionRequiredMixin, DetailView):
    permission_required = 'biblio_hub.view_autor'
    model = mo.Autor
    template_name = 'biblio_hub/autor/detalle_autor.html'


class EliminarAutor(LoginRequiredMixin, PermissionRequiredMixin, DeleteView):
    permission_required = 'biblio_hub.delete_autor'
    model = mo.Autor
    template_name = 'biblio_hub/autor/eliminar_autor.html'
    success_url = reverse_lazy('listado_autores')


class ListadoCategorias(ListView):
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


class ListadoEditoriales(LoginRequiredMixin, PermissionRequiredMixin, ListView):
    permission_required = 'biblio_hub.view_editorial'
    model = mo.Editorial
    template_name = 'biblio_hub/editorial/lista_editoriales.html'


class CrearEditorial(LoginRequiredMixin, PermissionRequiredMixin, CreateView):
    permission_required = 'biblio_hub.add_editorial'
    model = mo.Editorial
    form_class = fo.FormularioEditorial
    template_name = 'biblio_hub/editorial/formulario_editorial.html'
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


class ActualizarEditorial(LoginRequiredMixin, PermissionRequiredMixin, UpdateView):
    permission_required = 'biblio_hub.change_editorial'
    model = mo.Editorial
    object: mo.Editorial
    form_class = fo.FormularioEditorial
    template_name = 'biblio_hub/editorial/formulario_editorial.html'
    success_url = reverse_lazy('listado_editoriales')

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


class DetalleEditorial(LoginRequiredMixin, PermissionRequiredMixin, DetailView):
    permission_required = 'biblio_hub.view_editorial'
    model = mo.Editorial
    template_name = 'biblio_hub/editorial/detalle_editorial.html'


class EliminarEditorial(LoginRequiredMixin, PermissionRequiredMixin, DeleteView):
    permission_required = 'biblio_hub.delete_editorial'
    model = mo.Editorial
    template_name = 'biblio_hub/editorial/eliminar_editorial.html'
    success_url = reverse_lazy('listado_editoriales')


class ListadoEdiciones(ListView):
    model = mo.Edicion
    template_name = 'biblio_hub/edicion/lista_libros.html'


class CrearEdicion(LoginRequiredMixin, PermissionRequiredMixin, CreateView):
    permission_required = 'biblio_hub.add_edicion'
    form_class = fo.FormularioEdicion
    model = mo.Edicion
    template_name = 'biblio_hub/edicion/formulario_edicion.html'
    success_url = 'listado_ediciones'


class ActualizarEdicion(LoginRequiredMixin, PermissionRequiredMixin, UpdateView):
    permission_required = 'biblio_hub.change_edicion'
    form_class = fo.FormularioEdicion
    model = mo.Edicion
    template_name = 'biblio_hub/edicion/formulario_edicion.html'
    success_url = reverse_lazy('listado_ediciones')


class DetalleEdicion(LoginRequiredMixin, PermissionRequiredMixin, DetailView):
    permission_required = 'biblio_hub.view_edicion'
    model = mo.Edicion
    template_name = 'biblio_hub/edicion/detalle_edicion.html'


class EliminarEdicion(LoginRequiredMixin, PermissionRequiredMixin, DeleteView):
    permission_required = 'biblio_hub.delete_edicion'
    model = mo.Edicion
    template_name = 'biblio_hub/edicion/eliminar_edicion.html'
    success_url = reverse_lazy('listado_ediciones')


class ListadoLibros(ListView):
    model = mo.Libro
    template_name = 'biblio_hub/libro/lista_libros.html'


class CrearLibro(LoginRequiredMixin, PermissionRequiredMixin, CreateView):
    permission_required = 'biblio_hub.add_libro'
    form_class = fo.FormularioLibro
    model = mo.Libro
    template_name = 'biblio_hub/libro/formulario_libro.html'
    success_url = reverse_lazy('listado_libros')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        if self.request.POST:
            context['edicion_form'] = fo.FormularioEdicion(
                self.request.POST, prefix='edi')
        else:
            context['edicion_form'] = fo.FormularioEdicion(prefix='edi')
        return context

    def form_valid(self, form):
        context = self.get_context_data()
        edicion_form = context['edicion_form']

        if edicion_form.is_valid():
            with transaction.atomic():
                edicion = edicion_form.save()
                form.instance.edicion = edicion
                return super().form_valid(form)
        else:
            return self.render_to_response(self.get_context_data(form=form))


class ActualizarLibro(LoginRequiredMixin, PermissionRequiredMixin, UpdateView):
    permission_required = 'biblio_hub.change_libro'
    form_class = fo.FormularioLibro
    model = mo.Libro
    template_name = 'biblio_hub/libro/formulario_libro.html'
    success_url = reverse_lazy('listado_libros')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        edicion = context['form'].instance.edicion
        if self.request.POST:
            context['edicion_form'] = fo.FormularioEdicion(
                self.request.POST,
                instance=edicion,
                prefix='edi'
            )
        else:
            context['edicion_form'] = fo.FormularioEdicion(
                instance=edicion,
                prefix='edi'
            )
        return context

    def form_valid(self, form):
        context = self.get_context_data()
        edicion_form = context['edicion_form']

        if edicion_form.is_valid():
            with transaction.atomic():
                form.instance.edicion = edicion_form.save()
                return super().form_valid(form)
        else:
            return self.render_to_response(self.get_context_data(form=form))


class DetalleLibro(LoginRequiredMixin, PermissionRequiredMixin, DetailView):
    permission_required = 'biblio_hub.view_libro'
    model = mo.Libro
    template_name = 'biblio_hub/libro/detalle_libro.html'


class EliminarLibro(LoginRequiredMixin, PermissionRequiredMixin, DeleteView):
    permission_required = 'biblio_hub.delete_libro'
    model = mo.Libro
    template_name = 'biblio_hub/libro/eliminar_libro.html'
    success_url = reverse_lazy('listado_libros')


class ListadoInventarios(LoginRequiredMixin, PermissionRequiredMixin, ListView):
    permission_required = 'biblio_hub.view_inventario'
    model = mo.Inventario
    template_name = 'biblio_hub/inventario/lista_inventarios.html'


class CrearInventario(LoginRequiredMixin, PermissionRequiredMixin, CreateView):
    permission_required = 'biblio_hub.add_inventario'
    form_class = fo.FormularioInventario
    model = mo.Inventario
    template_name = 'biblio_hub/inventario/formulario_inventario.html'
    success_url = reverse_lazy('listado_inventarios')


class ActualizarInventario(LoginRequiredMixin, PermissionRequiredMixin, UpdateView):
    permission_required = 'biblio_hub.change_inventario'
    form_class = fo.FormularioInventario
    model = mo.Inventario
    template_name = 'biblio_hub/inventario/formulario_inventario.html'
    success_url = reverse_lazy('listado_inventarios')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        edicion = context['form'].instance.edicion
        if self.request.POST:
            context['edicion_form'] = fo.FormularioEdicion(
                self.request.POST,
                instance=edicion,
                prefix='edi'
            )
        else:
            context['edicion_form'] = fo.FormularioEdicion(
                instance=edicion,
                prefix='edi'
            )
        return context

    def form_valid(self, form):
        context = self.get_context_data()
        edicion_form = context['edicion_form']

        if edicion_form.is_valid():
            with transaction.atomic():
                form.instance.edicion = edicion_form.save()
                return super().form_valid(form)
        else:
            return self.render_to_response(self.get_context_data(form=form))


class DetalleInventario(LoginRequiredMixin, PermissionRequiredMixin, DetailView):
    permission_required = 'biblio_hub.view_inventario'
    model = mo.Inventario
    template_name = 'biblio_hub/inventario/detalle_inventario.html'


class EliminarInventario(LoginRequiredMixin, PermissionRequiredMixin, DeleteView):
    permission_required = 'biblio_hub.delete_inventario'
    model = mo.Inventario
    template_name = 'biblio_hub/inventario/eliminar_inventario.html'
    success_url = reverse_lazy('listado_inventarios')

class VistaParametros(TemplateView):
    template_name = 'biblio_hub/gestion/formulario_parametros.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['estados'] = mo.Estado.objects.all()
        context['ubicaciones'] = mo.Ubicacion.objects.all()

        context.setdefault('estado_form', fo.FormularioEstado(prefix='estado'))
        context.setdefault('ubicacion_form', fo.FormularioUbicacion(prefix='ubicacion'))
        return context

    def post(self, request, *args, **kwargs):
        if 'submit_estado' in request.POST:
            estado_form = fo.FormularioEstado(request.POST, prefix='estado')
            if estado_form.is_valid():
                estado_form.save()
                return redirect('parametros')
            return self.render_to_response(self.get_context_data(estado_form=estado_form))

        elif 'submit_ubicacion' in request.POST:
            ubicacion_form = fo.FormularioUbicacion(request.POST, prefix='ubicacion')
            if ubicacion_form.is_valid():
                ubicacion_form.save()
                return redirect('parametros')
            return self.render_to_response(self.get_context_data(ubicacion_form=ubicacion_form))

        return redirect('parametros')