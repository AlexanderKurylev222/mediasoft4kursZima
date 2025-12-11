from django.contrib import admin
from .models import CustomUser, UserQuestion
from django.contrib.auth.admin import UserAdmin

@admin.register(CustomUser)
class CustomUserAdmin(UserAdmin):
    fieldsets = UserAdmin.fieldsets + (
        (None, {'fields': ('phone_number',)}),
    )
    add_fieldsets = UserAdmin.add_fieldsets + (
        (None, {'fields': ('phone_number',)}),
    )

@admin.register(UserQuestion)
class UserQuestionAdmin(admin.ModelAdmin):
    list_display = ('full_name', 'phone_number', 'question', 'file', 'created_at')
    search_fields = ('full_name', 'phone_number', 'question')
    list_filter = ('created_at',)
    ordering = ('-created_at',)
    list_per_page = 10
