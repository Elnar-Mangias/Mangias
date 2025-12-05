# BlogProject/urls.py
from django.contrib import admin
from django.urls import path, include
# 💥 НОВЫЕ ИМПОРТЫ для ручного управления входом/выходом 💥
from django.contrib.auth import views as auth_views
#from django.views.generic.base import RedirectView

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('posts.urls')),

    # 💥 ИСПРАВЛЕНИЕ LOGOUT: Теперь он принимает GET-запрос 💥
    path('accounts/login/', auth_views.LoginView.as_view(), name='login'),
    path('accounts/logout/', auth_views.LogoutView.as_view(), name='logout'),
    # path('accounts/', include('django.contrib.auth.urls')), <-- ЭТУ СТРОКУ УДАЛИЛИ
]