from django.contrib import admin
from .models import Category, Product, Supplier

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ['nama_kategori', 'slug', 'tanggal_dibuat']
    prepopulated_fields = {'slug': ('nama_kategori',)}  
@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ['judul', 'harga', 'kondisi', 'status', 'penjual', 'kategori', 'tanggal_posting']
    list_filter = ['status', 'kondisi', 'kategori']
    search_fields = ['judul', 'deskripsi']

@admin.register(Supplier)
class SupplierAdmin(admin.ModelAdmin):
    list_display = ("nama_supplier", "nomor_telepon", "email")
    search_fields = ("nama_supplier", "email")
    list_filter = ("tanggal_terdaftar",)