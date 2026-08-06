from django.contrib import admin
from myapp.models import *

# Register your models here.
class AdmiinPortfolioAdmin(admin.ModelAdmin):  # Admin class
    list_display = ['id','company_name','date','rasm1']

admin.site.register(Portfolio, AdmiinPortfolioAdmin)  # ✅ MODEL, ADMIN CLASS

class AdmiinTypeAdmin(admin.ModelAdmin):  # Admin class
    list_display = ['id','nomi']

admin.site.register(Type, AdmiinTypeAdmin) 




class AdminServiceAdmin(admin.ModelAdmin):  # Admin class
    list_display = ['id','title','icon','created_at']

admin.site.register(Service, AdminServiceAdmin)  # ✅ MODEL, ADMIN CLASS


class AdminTeamAdmin(admin.ModelAdmin):  # Admin class
    list_display = ['id','name','position','created_at']

admin.site.register(Team, AdminTeamAdmin)

class AdminMurojaatAdmin(admin.ModelAdmin):  # Admin class
    list_display = ['id','name','mail', 'title','text','date']
admin.site.register(Murojaat,AdminMurojaatAdmin)