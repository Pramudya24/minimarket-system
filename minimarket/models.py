from django.db import models
from django.contrib.auth.models import User

class Category(models.Model):
    nama_kategori = models.CharField(max_length=100, unique=True)
    deskripsi = models.TextField(blank=True)
    slug = models.SlugField(unique=True)
    tanggal_dibuat = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        verbose_name_plural = "Categories"
        ordering = ['nama_kategori']
    
    def __str__(self):
        return self.nama_kategori


class Supplier(models.Model):
    nama_supplier = models.CharField(max_length=150)
    alamat = models.TextField(blank=True)
    nomor_telepon = models.CharField(max_length=20, blank=True)
    email = models.EmailField(blank=True, null=True)
    tanggal_terdaftar = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['nama_supplier']

    def __str__(self):
        return self.nama_supplier


class Product(models.Model):
    STATUS_CHOICES = [
        ('AVAILABLE', 'Available'),
        ('RESERVED', 'Reserved'),
        ('SOLD', 'Sold'),
    ]
    
    KONDISI_CHOICES = [
        ('BARU', 'Baru'),
        ('BEKAS_BAIK', 'Bekas - Baik'),
        ('BEKAS_LUMAYAN', 'Bekas - Lumayan'),
    ]
    
    judul = models.CharField(max_length=200)
    deskripsi = models.TextField()
    harga = models.DecimalField(max_digits=10, decimal_places=2)
    kondisi = models.CharField(max_length=20, choices=KONDISI_CHOICES, default='BEKAS_BAIK')
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='AVAILABLE')
    stok = models.PositiveIntegerField(default=1)
    tanggal_posting = models.DateTimeField(auto_now_add=True)
    tanggal_update = models.DateTimeField(auto_now=True)
    
    # RELASI
    penjual = models.ForeignKey(
        User, 
        on_delete=models.CASCADE,
        related_name='products'
    )
    kategori = models.ForeignKey(
        Category,
        on_delete=models.PROTECT,
        related_name='products'
    )

    supplier = models.ForeignKey(
        Supplier,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='products'
    )
    
    class Meta:
        ordering = ['-tanggal_posting']
    
    def __str__(self):
        return f"{self.judul} - Rp{self.harga}"
