from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from drf_spectacular.views import SpectacularAPIView, SpectacularSwaggerView

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/schema/', SpectacularAPIView.as_view(), name='schema'),
    path('api/docs/', SpectacularSwaggerView.as_view(url_name='schema'), name='swagger-ui'),
    path('api/projects/', include('portfolio_api.projects.urls')),
    path('api/skills/', include('portfolio_api.skills.urls')),
    path('api/contact/', include('portfolio_api.contact.urls')),
    path('api/about/', include('portfolio_api.core.about_urls')),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
