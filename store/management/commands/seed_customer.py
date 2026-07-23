from django.core.management.base import BaseCommand
import pandas as pd
from store.models import Customer

class Command(BaseCommand):
    def handle(self,*args,**kwargs):
        df = pd.read_csv("Customer.csv")
        df["birthdate"] = pd.to_datetime(
            df["birthdate"],
            format="%m/%d/%Y"
        )
        
        for _, row in df.iterrows():
            Customer.objects.create(
                first_name = row["first_name"],
                last_name = row["last_name"],
                email = row["email"],
                phone = row["phone"],
                birthdate = row["birthdate"],
                membership = row["membership"],
            )
        self.stdout.write(
                self.style.SUCCESS("Customer Imported")
        )
            