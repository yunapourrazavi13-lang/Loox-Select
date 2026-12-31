from django.core.management.base import BaseCommand
from products.models import Brand, Product
class Command(BaseCommand):
    help = "Load a few clearly-labelled demo perfume products"
    def handle(self, *args, **kwargs):
        data = [
          ("Dior","dior","Sauvage Elixir","sauvage-elixir",60,148000000,"چوبی و ادویه‌ای","گرم، تلخ، رسمی","https://images.unsplash.com/photo-1594035910387-fea47794261f?w=900"),
          ("Chanel","chanel","Bleu de Chanel","bleu-de-chanel",100,172000000,"چوبی معطر","شیک، روزمره، چهارفصل","https://images.unsplash.com/photo-1592945403244-b3fbafd7f539?w=900"),
          ("Tom Ford","tom-ford","Oud Wood","oud-wood",50,215000000,"چوبی شرقی","گرم، لوکس، خاص","https://images.unsplash.com/photo-1615634260167-c8cdede054de?w=900"),
          ("Versace","versace","Bright Crystal","bright-crystal",90,98000000,"گلی میوه‌ای","خنک، لطیف، روزانه","https://images.unsplash.com/photo-1595425970377-c9703cf48b6d?w=900"),
        ]
        for bn,bs,pn,ps,vol,price,fam,profile,image in data:
            brand,_=Brand.objects.get_or_create(slug=bs,defaults={"name":bn})
            Product.objects.update_or_create(slug=ps,defaults={"name":pn,"brand":brand,"volume_ml":vol,"price_rial":price,"stock":10,"fragrance_family":fam,"scent_profile":profile,"description":"نمونه نمایشی کاتالوگ LOOX SELECT با اطلاعات اولیه رایحه.","image_url":image})
        self.stdout.write(self.style.SUCCESS("Demo catalog loaded."))
