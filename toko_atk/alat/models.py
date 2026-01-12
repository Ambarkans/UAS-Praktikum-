from django.db import models

# Create your models here.

class AlatTulis(models.Model):
    nama_barang = models.CharField(max_length=100)
    harga = models.IntegerField()
    stok = models.IntegerField()
    kategori = models.CharField(max_length=50)

    def __str__(self):
        return self.nama_barang
