from django.shortcuts import render, redirect, get_object_or_404
from .models import Mahsulot
from .forms import MahsulotForm
def royxat(request):
    mahsulotlar = Mahsulot.objects.all()
    return render(request, 'royxat.html', {'mahsulotlar': mahsulotlar})
def qoshish(request):
    if request.method == 'POST':
        form = MahsulotForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('royxat')
    else:
        form = MahsulotForm()
    return render(request, 'forma.html', {'form': form, 'title': "yangi Mahsulot Qoshish"})
def tahrirlash(request, pk):
    mahsulot = get_object_or_404(Mahsulot, pk=pk)
    if request.method == 'POST':
        form = MahsulotForm(request.POST, instance=mahsulot)
        if form.is_valid():
            form.save()
            return redirect('royxat')
    else:
        form = MahsulotForm(instance=mahsulot)
    return render(request, 'forma.html', {'form': form, 'title': "mahsulotni tahrirlash"})
def ochirish(request, pk):
    mahsulot = get_object_or_404(Mahsulot, pk=pk)
    if request.method == 'POST':
        mahsulot.delete()
        return redirect('royxat')
    return render(request, 'ochirish.html', {'mahsulot': mahsulot})