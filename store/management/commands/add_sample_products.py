from django.core.management.base import BaseCommand
from store.models import Product
from decimal import Decimal


class Command(BaseCommand):
    help = 'Add sample products to the database'

    def handle(self, *args, **options):
        # Sample products data
        products_data = [
            {
                'title': 'iPhone 15 Pro Max',
                'description': 'Latest iPhone with titanium design, A17 Pro chip, and professional camera system. Features 6.7-inch Super Retina XDR display and up to 1TB storage.',
                'price': Decimal('1199.99'),
                'stock': 45,
                'is_active': True
            },
            {
                'title': 'Samsung Galaxy S24 Ultra',
                'description': 'Premium Android flagship with S Pen, 200MP camera, and Snapdragon 8 Gen 3. Features 6.8-inch Dynamic AMOLED display and titanium frame.',
                'price': Decimal('1299.99'),
                'stock': 38,
                'is_active': True
            },
            {
                'title': 'MacBook Air M3',
                'description': 'Ultra-thin laptop with Apple M3 chip, 13.6-inch Liquid Retina display, and up to 18 hours battery life. Perfect for work and creativity.',
                'price': Decimal('1099.99'),
                'stock': 52,
                'is_active': True
            },
            {
                'title': 'Sony WH-1000XM5',
                'description': 'Industry-leading noise-canceling headphones with 30-hour battery life, premium sound quality, and comfortable design for all-day wear.',
                'price': Decimal('399.99'),
                'stock': 67,
                'is_active': True
            },
            {
                'title': 'Nike Air Jordan 1 Retro',
                'description': 'Classic basketball sneakers with premium leather construction, Air-Sole unit for cushioning, and iconic design that never goes out of style.',
                'price': Decimal('179.99'),
                'stock': 89,
                'is_active': True
            },
            {
                'title': 'Canon EOS R6 Mark II',
                'description': 'Full-frame mirrorless camera with 24.2MP sensor, 4K video recording, and advanced autofocus system. Perfect for photography enthusiasts.',
                'price': Decimal('2499.99'),
                'stock': 23,
                'is_active': True
            },
            {
                'title': 'Apple Watch Series 9',
                'description': 'Latest smartwatch with S9 chip, health monitoring features, and always-on Retina display. Available in various sizes and colors.',
                'price': Decimal('399.99'),
                'stock': 74,
                'is_active': True
            },
            {
                'title': 'Samsung 65" QLED 4K TV',
                'description': 'Premium 4K QLED TV with Quantum Dot technology, HDR support, and smart TV features. Perfect for home entertainment.',
                'price': Decimal('1499.99'),
                'stock': 31,
                'is_active': True
            },
            {
                'title': 'Dell XPS 13 Plus',
                'description': 'Ultrabook with 13th Gen Intel processors, 13.4-inch InfinityEdge display, and premium build quality. Ideal for professionals.',
                'price': Decimal('1299.99'),
                'stock': 41,
                'is_active': True
            },
            {
                'title': 'GoPro HERO11 Black',
                'description': 'Action camera with 5.3K video, 27MP photos, and HyperSmooth 5.0 stabilization. Perfect for adventure and sports recording.',
                'price': Decimal('499.99'),
                'stock': 56,
                'is_active': True
            },
            {
                'title': 'Bose QuietComfort 45',
                'description': 'Premium noise-canceling headphones with 24-hour battery life, comfortable ear cushions, and exceptional sound quality.',
                'price': Decimal('329.99'),
                'stock': 62,
                'is_active': True
            },
            {
                'title': 'iPad Pro 12.9" M2',
                'description': 'Professional tablet with M2 chip, 12.9-inch Liquid Retina XDR display, and Apple Pencil support. Perfect for creative work.',
                'price': Decimal('1099.99'),
                'stock': 28,
                'is_active': True
            }
        ]

        # Add products to database
        created_count = 0
        for product_data in products_data:
            product, created = Product.objects.get_or_create(
                title=product_data['title'],
                defaults=product_data
            )
            if created:
                created_count += 1
                self.stdout.write(
                    self.style.SUCCESS(f'✓ Created product: {product.title}')
                )
            else:
                self.stdout.write(
                    self.style.WARNING(f'⚠ Product already exists: {product.title}')
                )

        self.stdout.write(
            self.style.SUCCESS(
                f'\n🎉 Successfully added {created_count} new products!'
            )
        )
        self.stdout.write(
            self.style.SUCCESS(
                f'📊 Total products in database: {Product.objects.count()}'
            )
        ) 