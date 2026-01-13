from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from accounts import views as accounts_views  # import root redirect view
from django.http import HttpResponse  # Add this

# Simple home view for root URL (temporary test)
def home_view(request):
    return HttpResponse("MakeChef Live 🔥")  # Simple test response

urlpatterns = [
    path('', home_view, name='home'),  # 🔥 Fixed root URL

    path('admin/', admin.site.urls),

    # Apps
    path('recipes/', include('recipes.urls')),
    path('accounts/', include('accounts.urls')),
    path('dietplan/', include('dietplan.urls')),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)