from django.contrib import admin
from django.urls import path, include, re_path
from django.shortcuts import render 
from django.views.decorators.csrf import ensure_csrf_cookie # <--- Import Penting

# Fungsi ini memaksa browser menerima Token Keamanan (CSRF)
@ensure_csrf_cookie
def render_react(request):
    return render(request, "index.html")

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', include('api.urls')),
    
    # Ubah bagian paling bawah menjadi memanggil fungsi render_react
    re_path(r'^.*$', render_react),
]