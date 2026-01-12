from django.shortcuts import render

# Create your views here.
from django.shortcuts import render, redirect, get_object_or_404
from .models import AlatTulis

# FUNGSI + PERULANGAN
def hitung_total_stok():
    total = 0
    for item in AlatTulis.objects.all():
        total += item.stok
    return total

# READ
def index(request):
    data = AlatTulis.objects.all()
    total_stok = hitung_total_stok()
    return render(request, 'alat/index.html', {
        'data': data,
        'total_stok': total_stok
    })

# CREATE
def tambah(request):
    if request.method == "POST":
        AlatTulis.objects.create(
            nama_barang=request.POST['nama'],
            harga=request.POST['harga'],
            stok=request.POST['stok'],
            kategori=request.POST['kategori']
        )
        return redirect('/')
    return render(request, 'alat/tambah.html')

# UPDATE
def edit(request, id):
    barang = get_object_or_404(AlatTulis, id=id)
    if request.method == "POST":
        barang.nama_barang = request.POST['nama']
        barang.harga = request.POST['harga']
        barang.stok = request.POST['stok']
        barang.kategori = request.POST['kategori']
        barang.save()
        return redirect('/')
    return render(request, 'alat/edit.html', {'barang': barang})

# DELETE
def hapus(request, id):
    barang = get_object_or_404(AlatTulis, id=id)
    barang.delete()
    return redirect('/')
