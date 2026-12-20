from django.urls import path

from apps.business import views, visibility, pos_recovery

app_name = "business"
urlpatterns = [
    path("commerce/point-de-vente/brouillon/", pos_recovery.draft_view, name="pos_draft"),
    path("commerce/balance-agee/", visibility.aged, name="aged"),
    path("commerce/rapprochement/", visibility.reconciliation, name="reconciliation"),
    path("commerce/", views.dashboard, name="dashboard"),
    path("commerce/parametrage/", views.settings_view, name="settings"),
    path("commerce/point-de-vente/", views.pos, name="pos"),
    path("commerce/point-de-vente/vendre/", views.pos_sale, name="pos_sale"),
    path("commerce/point-de-vente/fermer/", views.pos_close, name="pos_close"),
    path("commerce/ticket/<uuid:pk>/", views.ticket, name="ticket"),
    path("commerce/stock/entree/", views.stock_in, name="stock_in"),
    path("commerce/stock/sortie/", views.stock_out, name="stock_out"),
    path("commerce/stock/transformation/", views.stock_transform, name="stock_transform"),
    path("commerce/stock/inventaire-physique/", views.stock_count, name="stock_count"),
    path("commerce/statistiques/<str:key>/", views.report, name="report"),
]
