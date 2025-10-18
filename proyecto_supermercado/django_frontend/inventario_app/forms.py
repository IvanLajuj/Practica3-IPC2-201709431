from django import forms

class ProductForm(forms.Form):
    nombre = forms.CharField(max_length=200)
    categoria = forms.CharField(max_length=100)
    descripcion = forms.CharField(widget=forms.Textarea, required=False)
    precio = forms.DecimalField(min_value=0, max_digits=10, decimal_places=2)
    cantidad = forms.IntegerField(min_value=0)
    fecha_vencimiento = forms.DateField(required=False, input_formats=['%Y-%m-%d'])
