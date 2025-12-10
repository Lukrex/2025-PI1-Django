from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('aplikacia/', include('aplikacia.urls')),
    path('kalkulacka/', include('kalkulacka.urls')),
    path('cisla_app/', include('cisla_app.urls')),
    path('skuska/', include('skuska.urls')),
]