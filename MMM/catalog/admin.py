from django.contrib import admin
from django.db import models
from django.utils.html import format_html
from .models import Product
admin.site.register(Product)