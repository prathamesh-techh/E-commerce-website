from django.contrib import admin
from ecommerce.models import Contact, Product, Customer,Cart,Payment,OrderPlaced

# Register your models here.
admin.site.register(Contact)
admin.site.register(Product)
admin.site.register(Customer)
admin.site.register(Cart)
admin.site.register(Payment)
admin.site.register(OrderPlaced)
