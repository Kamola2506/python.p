from django.contrib import admin
from .models import Fedback

admin.site.register(Fedback)
class FeedbackAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'question', 'created_at', 'updated_at','answered_by')
