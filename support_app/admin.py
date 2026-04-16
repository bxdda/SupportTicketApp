from django.contrib import admin
from .models import Ticket

# Chaughn Robin (bxdda)

class TicketAdmin(admin.ModelAdmin):                                                    # This class will show tickets in admin + customize how the admin page displays them
    list_display = (                                                                    # This tuple holds all the string values requested in the instructions for the admin list view
        'title',
        'status',
        'priority',
        'requester_name',
        'assigned_to',
        'created_at',
)
    
    search_fields = (                                                                   # This tuple holds the fields that will be searched
        'title',
        'requester_name',
        'requester_email',
    )

    list_filter = (                                                                     # This tuple holds the fields that will be used for filtering
        'status',
        'priority',        
    )

    ordering = (                                                                        # This tuple tells django the correct way to order results
        '-priority',
        'created_at',
    )

    
   
    @admin.action(description="Mark selected tickets as Resolved")                      # Got some help from GPT for this decorator, gives a label for the drop down
    def mark_resolved(self, request, queryset):
        queryset.update(status='RESOLVED')
    
    actions = ['mark_resolved']

admin.site.register(Ticket, TicketAdmin)                                                # This registers the Ticket model in django, with the TicketAdmin class

