from django.shortcuts import render
from django.http import HttpResponse
from store.models import Product, Collection, orderItem, Order, Customer
from django.db.models import Count, Q, F, DecimalField, Func, Value, ExpressionWrapper
from django.db.models.functions import Concat
from django.db.models.aggregates import Sum, Max, Min
from django.contrib.contenttypes.models import ContentType
from tag.models import Tag,TaggedItem

def playground_view(request):
    discounted_price = ExpressionWrapper(F('unit_price') * 0.8, output_field=DecimalField())
    product = Product.objects.annotate(discounted_price= discounted_price)
    tags = TaggedItem.objects.get_tag_for(Product,1)
        
    

    return render(request, 'index.html', {'product': product})