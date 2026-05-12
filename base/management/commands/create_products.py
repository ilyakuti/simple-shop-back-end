from django.core.management.base import BaseCommand
from faker import Faker
import random
from decimal import Decimal
from base.models import Product  # اسم اپت رو بذار

fake = Faker()

class Command(BaseCommand):
    help = "Create 70 fake products"

    def handle(self, *args, **kwargs):

        brands = ["Apple", "Samsung", "Sony", "Xiaomi", "LG", "Asus", "Lenovo"]

        products = [
            Product(
                product_name=f"{fake.word().capitalize()} {fake.word().capitalize()}",
                product_price=Decimal(random.uniform(100, 5000)).quantize(Decimal("0.01")),
                product_description=fake.text(max_nb_chars=200),
                product_brand=random.choice(brands),
                product_model=f"Model-{random.randint(100,999)}",
                product_availability=random.choice([True, False]),
                # product_image ست نمی‌کنیم → default استفاده میشه
            )
            for _ in range(70)
        ]

        Product.objects.bulk_create(products)

        self.stdout.write(
            self.style.SUCCESS("✅ 70 products created successfully!")
        )
