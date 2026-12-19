from django.urls import path

from apps.treasury import views,momo_views

app_name = "treasury"
urlpatterns = [path("transport/tresorerie/planification/", views.planning, name="planning"), path("transport/tresorerie/remboursements/", views.refund_lookup, name="refund_lookup"), path("transport/tresorerie/ma-caisse/", views.till, name="till")]

urlpatterns += [
    path('transport/tresorerie/mobile-money/',momo_views.dashboard,name='mobile_money'),
    path('transport/tresorerie/mobile-money/compte/',momo_views.configure,name='mobile_money_configure'),
    path('transport/tresorerie/mobile-money/compte/<uuid:pk>/',momo_views.configure,name='mobile_money_configure_edit'),
    path('api/mobile-money/mtn/<uuid:reference>/',momo_views.callback,name='mobile_money_callback'),
]
