"""Espace personnel › Carnet d'adresses."""
from django.core.exceptions import PermissionDenied
from django.urls import reverse

from apps.core.errors import BusinessError
from apps.espace.forms import ContactForm
from apps.espace.models import Contact
from apps.espace.services import can_edit_contact, check_contact, visible_contacts
from apps.ui.crud import Action, Col, CrudScreen

PUBLIC_RIGHT = "ADMIN.contacts.manage"


class ContactScreen(CrudScreen):
    id, menu, title, base, function = "perso-contacts", "perso", "Carnet d'adresses", "moi/contacts", "contacts"
    model, form_class = Contact, ContactForm
    status_field = "scope"
    status_styles = {"PUBLIC": "solid", "PRIVATE": "out"}
    search_fields = ["last_name", "first_name", "company_name", "job_title", "work_email", "personal_email",
                     "work_phone", "personal_phone"]
    columns = [Col("name", "Nom et fonction", value=lambda o: f"{o}{' · ' + o.job_title if o.job_title else ''}",
                   sort="last_name"),
               Col("company_name", "Entreprise", sort="company_name"),
               Col("contact", "Courriel et contact", "wrap",
                   value=lambda o: " · ".join(x for x in [o.best_email, o.best_phone] if x)),
               Col("scope", "Portée", "status")]
    row_actions = [Action("write", "Écrire un e-mail", "mail", "link",
                          lambda s, o: reverse("espace:mailbox") + f"?compose=1&to={o.best_email}",
                          visible=lambda o, u: bool(o.best_email))]

    # L'espace personnel ne demande que l'authentification ; l'édition d'un contact
    # public d'autrui exige ADMIN.contacts.manage.
    def has(self, request, priv):
        return True

    def get_queryset(self, request):
        return visible_contacts(request.user).order_by("last_name", "first_name")

    def _guard(self, request, obj):
        if obj is not None and not can_edit_contact(request.user, obj):
            raise PermissionDenied("Seul le propriétaire (ou un gestionnaire des contacts publics) peut modifier ce contact.")

    def edit_view(self, request, pk):
        self._guard(request, self.get_object(request, pk))
        return super().edit_view(request, pk)

    def delete_view(self, request, pk):
        self._guard(request, self.get_object(request, pk))
        return super().delete_view(request, pk)

    def label(self, o):
        return str(o)

    def initial(self, request, source=None):
        if source is not None:
            return super().initial(request, source)
        return {"scope": Contact.PUBLIC if request.user.has_priv(PUBLIC_RIGHT) else Contact.PRIVATE}

    def perform_save(self, request, form, is_new):
        was_public = not is_new and Contact.objects.filter(pk=form.instance.pk, scope=Contact.PUBLIC).exists()
        c = form.save(commit=False)
        if is_new:
            c.company, c.owner = request.company, request.user
        # Sharing a contact with the whole company needs its own right (QA DEF-19).
        if c.scope == Contact.PUBLIC and not was_public and not request.user.has_priv(PUBLIC_RIGHT):
            raise BusinessError("CONTACT_PUBLIC_RIGHT", field="scope")
        check_contact(c)
        c.save()
        return c

    def perform_delete(self, request, o):
        self._guard(request, o)
        o.soft_delete()


SCREENS = [ContactScreen()]
