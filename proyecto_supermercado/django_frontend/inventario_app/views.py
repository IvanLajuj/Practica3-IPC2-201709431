from django.shortcuts import render, redirect
from django.urls import reverse
from django.contrib import messages
import requests
from .forms import ProductForm

API_BASE = 'http://127.0.0.1:5000'

def product_list(request):
    try:
        r = requests.get(f'{API_BASE}/productos', timeout=5)
        r.raise_for_status()
        products = r.json()
    except requests.RequestException as e:
        messages.error(request, f'Error al conectar con API: {e}')
        products = []
    return render(request, 'inventario_app/product_list.html', {'products': products})

def product_detail(request, product_id):
    try:
        r = requests.get(f'{API_BASE}/productos/{product_id}', timeout=5)
        r.raise_for_status()
        product = r.json()
    except requests.HTTPError as e:
        messages.error(request, 'Producto no encontrado')
        return redirect('product_list')
    except requests.RequestException as e:
        messages.error(request, f'Error al conectar con API: {e}')
        return redirect('product_list')
    return render(request, 'inventario_app/product_detail.html', {'product': product})

def product_create(request):
    if request.method == 'POST':
        form = ProductForm(request.POST)
        if form.is_valid():
            payload = form.cleaned_data
            try:
                r = requests.post(f'{API_BASE}/productos', json=payload, timeout=5)
                r.raise_for_status()
                messages.success(request, 'Producto creado correctamente')
                return redirect('product_list')
            except requests.HTTPError as e:
                try:
                    err = r.json()
                    messages.error(request, f'Error API: {err}')
                except Exception:
                    messages.error(request, f'Error API: {e}')
        else:
            messages.error(request, 'Formulario inválido')
    else:
        form = ProductForm()
    return render(request, 'inventario_app/product_form.html', {'form': form})

def product_update(request, product_id):
    try:
        r = requests.get(f'{API_BASE}/productos/{product_id}', timeout=5)
        r.raise_for_status()
        data = r.json()
    except requests.RequestException:
        messages.error(request, 'No se pudo obtener el producto')
        return redirect('product_list')

    if request.method == 'POST':
        form = ProductForm(request.POST)
        if form.is_valid():
            payload = form.cleaned_data
            try:
                r = requests.put(f'{API_BASE}/productos/{product_id}', json=payload, timeout=5)
                r.raise_for_status()
                messages.success(request, 'Producto actualizado')
                return redirect('product_detail', product_id=product_id)
            except requests.RequestException as e:
                messages.error(request, f'Error al actualizar: {e}')
    else:
        initial = {
            'nombre': data.get('nombre'),
            'categoria': data.get('categoria'),
            'descripcion': data.get('descripcion'),
            'precio': data.get('precio'),
            'cantidad': data.get('cantidad'),
            'fecha_vencimiento': data.get('fecha_vencimiento')
        }
        form = ProductForm(initial=initial)
    return render(request, 'inventario_app/product_form.html', {'form': form, 'edit': True})

def product_delete(request, product_id):
    if request.method == 'POST':
        try:
            r = requests.delete(f'{API_BASE}/productos/{product_id}', timeout=5)
            r.raise_for_status()
            messages.success(request, 'Producto eliminado')
        except requests.RequestException as e:
            messages.error(request, f'Error al eliminar: {e}')
        return redirect('product_list')
    else:
        try:
            r = requests.get(f'{API_BASE}/productos/{product_id}', timeout=5)
            r.raise_for_status()
            product = r.json()
        except requests.RequestException:
            messages.error(request, 'No se pudo obtener el producto')
            return redirect('product_list')
        return render(request, 'inventario_app/product_confirm_delete.html', {'product': product})
