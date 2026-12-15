from django.contrib import admin
from .models import Card, Reading, ReadingCard


admin.site.register(Card)
admin.site.register(Reading)
admin.site.register(ReadingCard)
