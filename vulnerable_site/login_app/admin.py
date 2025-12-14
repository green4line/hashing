from django.contrib import admin
from .models import VulnerableUser, SecureUser

@admin.register(VulnerableUser)
class VulnerableUserAdmin(admin.ModelAdmin):
    list_display = ('username', 'password_hash', 'created_at')
    search_fields = ('username',)
    readonly_fields = ('created_at',)

@admin.register(SecureUser)
class SecureUserAdmin(admin.ModelAdmin):
    list_display = ('username', 'password_hash', 'created_at')
    search_fields = ('username',)
    readonly_fields = ('created_at',)
