from django import forms
from .models import Customer

class CustomerForm(forms.ModelForm):
    class Meta:
        model = Customer
        fields = ['Name', 'Email', 'Address', 'Country', 'Contact_number1', 'Contact_number2']
        