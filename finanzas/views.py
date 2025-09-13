from django.shortcuts import render, redirect
from .models import Ingreso, Gasto
from .forms import IngresoForm, GastoForm

def home(request):
    ingresos = Ingreso.objects.all()
    gastos = Gasto.objects.all()

    total_ingresos = sum(i.monto for i in ingresos)
    total_gastos = sum(g.monto for g in gastos)
    balance = total_ingresos - total_gastos

    return render(request, 'finanzas/home.html', {
        'ingresos': ingresos,
        'gastos': gastos,
        'total_ingresos': total_ingresos,
        'total_gastos': total_gastos,
        'balance': balance
    })

def agregar_ingreso(request):
    if request.method == 'POST':
        form = IngresoForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('home')
    else:
        form = IngresoForm()
    return render(request, 'finanzas/form.html', {'form': form, 'titulo': 'Agregar Ingreso'})

def agregar_gasto(request):
    if request.method == 'POST':
        form = GastoForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('home')
    else:
        form = GastoForm()
    return render(request, 'finanzas/form.html', {'form': form, 'titulo': 'Agregar Gasto'})
