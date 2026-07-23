import pandas as pd

from django.core.management.base import BaseCommand

from store.models import Product, Collection

class Command(BaseCommand):
    help = "Import products"
    
    def handle(self,*args,**kwargs):
        df = pd.read_csv("MOCK_DATA.csv")
        
        for _, row in df.iterrows():
            Product.objects.create(
                name=row["name"],
                slug=row["slug"],
                description=row["description"],
                unit_price=row["unit_price"],
                inventory_count=row["inventory_count"],
                collection=Collection.objects.get(id=row["collection"]),
                created_at = row["created_at"],
                updated_at = row["updated_at"]
            )
            
        self.stdout.write(
            self.style.SUCCESS("Products Imported")
        )