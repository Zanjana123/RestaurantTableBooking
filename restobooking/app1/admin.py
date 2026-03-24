from django.contrib import admin
from .models import Restaurant, Reservation,Table, Menu

admin.site.register(Restaurant)
admin.site.register(Reservation)
admin.site.register(Table)
admin.site.register(Menu)
