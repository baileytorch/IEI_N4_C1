from datetime import date
from contextlib import nullcontext
from types import SimpleNamespace
from unittest.mock import Mock, patch

from django.test import SimpleTestCase

from .forms import FormularioAutor, FormularioEdicion
from .views import ActualizarLibro, CrearLibro


class LibroEdicionViewTests(SimpleTestCase):
    def test_date_widgets_render_iso_values(self):
        widgets = [
            FormularioAutor.base_fields['fecha_nacimiento'].widget,
            FormularioAutor.base_fields['fecha_defuncion'].widget,
            FormularioEdicion.base_fields['fecha_edicion'].widget,
        ]

        for widget in widgets:
            rendered = widget.render('fecha', date(2026, 12, 13))

            self.assertIn('value="2026-12-13"', rendered)

    def test_create_libro_saves_and_associates_edicion(self):
        self.assert_edicion_is_saved_and_associated(CrearLibro)

    def test_update_libro_saves_and_associates_edicion(self):
        self.assert_edicion_is_saved_and_associated(ActualizarLibro)

    def assert_edicion_is_saved_and_associated(self, view_class):
        edicion = object()
        libro = SimpleNamespace(edicion=None)
        form = Mock()
        form.instance = libro
        form.save.return_value = libro
        edicion_form = Mock()
        edicion_form.is_valid.return_value = True
        edicion_form.save.return_value = edicion

        view = view_class()
        view.get_context_data = Mock(return_value={
            'edicion_form': edicion_form
        })

        with patch(
            'biblio_hub.views.transaction.atomic',
            return_value=nullcontext()
        ):
            response = view.form_valid(form)

        self.assertIs(libro.edicion, edicion)
        edicion_form.save.assert_called_once_with()
        form.save.assert_called_once_with()
        self.assertEqual(response.status_code, 302)
