from django.db import models
from django.contrib.auth.models import User

# Chaughn Robin (bxdda)


class Ticket(models.Model):
    title                   = models.CharField(max_length=200)                          # Using charField as this is a one-liner, shorter text field
    description             = models.TextField()                                        # Using textField as this is a multi-liner, longer text field

    STATUS_CHOICES = [                                                                  # List of tuples for status choices. (x, y) => x is the stored value & y is the label shown to the user
        ('NEW', 'New'),
        ('IN_PROGRESS', 'In Progress'),
        ('RESOLVED', 'Resolved'),
    ]
    status                  = models.CharField(max_length=15, choices=STATUS_CHOICES, default='NEW')       # Max length = 15, choices = status_choices list, default set to New

    class Priority(models.IntegerChoices):                                                                 # Priority class that uses IntegerChoices, assigns each choice an int value for ordering later on
        LOW = 1, 'Low'
        MEDIUM = 2, 'Medium'
        HIGH = 3, 'High'
    
    priority                = models.IntegerField(choices=Priority.choices, default=Priority.MEDIUM)            # Initially had this as a charField, but changed it to IntegerField considering the ordering requirement later on

    requester_name          = models.CharField(max_length=150)                          # Using charField as this is a one-liner, shorter text field

    requester_email         = models.EmailField(max_length=254)                         # Using emailField as this is the django standard field for emails

    assigned_to             = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True)     
    # Using django's user system which matches a foreignkey to a user
    # If the user is deleted, it sets the field to NULL
    # null=True, the field can be null in the database
    # blank=True, the field can be blank in forms/admin

    created_at              = models.DateTimeField(auto_now_add=True)                   # Creation timestamp, auto_now_add=True tells django to automatically fill in this data/time field when the row is created

    updated_at              = models.DateTimeField(auto_now=True)                       # Updated timestamp, auto_now=True tells django to update this field everytime everytime the object is saved

    def __str__(self):
        return self.title + " [" + self.get_priority_display() + "]"                    # toString for Ticket object, will print ' TICKET_TITLE [PRIORITY] '
        #return f"{self.title} [{self.get_priority_display()}]"                         # I'm mainly a java dev, so here is the more pythonic way of writing this line    