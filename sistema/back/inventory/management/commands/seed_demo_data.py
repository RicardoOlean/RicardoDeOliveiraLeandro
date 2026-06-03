from django.contrib.auth.models import User
from django.core.management.base import BaseCommand

from inventory.models import Product, StockMovement


class Command(BaseCommand):
    help = 'Cria dados iniciais para demonstração da aplicação.'

    def handle(self, *args, **options):
        # Usuários não serão criados pelo seed para ambientes simples.
        # Caso exista um usuário no banco, pode ser usado como responsável.
        admin_user = None
        demo_user = None

        products = [
            {
                'name': 'Martelo de Unha 500g',
                'description': 'Martelo com cabo de fibra e cabeça de aço.',
                'category': 'Martelos',
                'material': 'Aço e fibra',
                'size': '500g',
                'weight': 0.50,
                'minimum_stock': 5,
                'quantity': 18,
            },
            {
                'name': 'Chave de Fenda Isolada 3/16',
                'description': 'Chave de fenda com revestimento isolante e ponta imantada.',
                'category': 'Chaves de Fenda',
                'material': 'Aço cromo vanádio',
                'size': '3/16',
                'weight': 0.18,
                'minimum_stock': 8,
                'quantity': 12,
            },
            {
                'name': 'Alicate Universal 8"',
                'description': 'Alicate para corte, dobra e fixação de materiais.',
                'category': 'Alicates',
                'material': 'Aço carbono',
                'size': '8 polegadas',
                'weight': 0.32,
                'minimum_stock': 6,
                'quantity': 9,
            },
        ]

        created_products = []
        for data in products:
            product, _ = Product.objects.update_or_create(name=data['name'], defaults=data)
            created_products.append(product)

        if not StockMovement.objects.exists():
            # Cria movimentos sem atribuir responsável (campo opcional agora)
            StockMovement.objects.create(
                product=created_products[0],
                movement_type=StockMovement.ENTRY,
                quantity=4,
                movement_date='2026-06-01',
                note='Reposição inicial do almoxarifado.',
                resulting_stock=created_products[0].quantity,
            )
            StockMovement.objects.create(
                product=created_products[1],
                movement_type=StockMovement.EXIT,
                quantity=2,
                movement_date='2026-06-02',
                note='Saída para manutenção.',
                resulting_stock=created_products[1].quantity,
            )
            StockMovement.objects.create(
                product=created_products[2],
                movement_type=StockMovement.ENTRY,
                quantity=3,
                movement_date='2026-06-03',
                note='Entrada de lote complementar.',
                resulting_stock=created_products[2].quantity,
            )

        self.stdout.write(self.style.SUCCESS('Dados iniciais criados com sucesso.'))