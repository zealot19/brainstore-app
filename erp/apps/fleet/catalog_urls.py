from apps.fleet.catalog_screens import SCREENS

urlpatterns = [url for screen in SCREENS for url in screen.urls()]
