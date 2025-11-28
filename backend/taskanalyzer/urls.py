from django.contrib import admin
from django.urls import path, include
from django.views.generic import TemplateView
from django.conf import settings
from django.conf.urls.static import static
import os

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/tasks/', include('tasks.urls')),
    path('', TemplateView.as_view(template_name='../frontend/index.html'), name='home'),
]

# Serve frontend files directly (FIXES 404s)
if settings.DEBUG:
    frontend_path = os.path.join(settings.BASE_DIR.parent, 'frontend')
    urlpatterns += static('/static/', document_root=frontend_path)
    urlpatterns += static('/script.js', document_root=os.path.join(frontend_path, 'script.js'))
    urlpatterns += static('/styles.css', document_root=os.path.join(frontend_path, 'styles.css'))
