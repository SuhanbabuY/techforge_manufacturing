from django import forms
from .models import part

class partform(forms.ModelForm):
    class Meta:
        model = part
        fields = ['part_name', 'material', 'unit_cost', 'stock_quantity']
        widgets={
            'part_name': forms.TextInput(attrs={'class':'form-control'}),
            'material': forms.TextInput(attrs={'class':'form-control'}),
            'unit_cost': forms.NumberInput(attrs={'class':'form-control'}),
            'stock_quantity': forms.NumberInput(attrs={'class':'form-control'}),
            
        }