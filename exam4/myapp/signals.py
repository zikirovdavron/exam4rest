from django.db.models.signals import post_save
from django.dispatch import receiver
from .models import CustomUser, Profile, Sale
from django.views.decorators.csrf import csrf_exempt
from django.utils.decorators import method_decorator


@method_decorator(csrf_exempt, name='dispatch')
@receiver(post_save, sender=CustomUser)
def create_profile(sender, instance, created, **kwargs):
    if created:
        Profile.objects.create(user=instance)

        
@method_decorator(csrf_exempt, name='dispatch')
@receiver(post_save, sender=Sale)
def update_profile_on_sale(sender, instance, created, **kwargs):
    if created:
        user = instance.user
        product = instance.product
        qty = instance.quantity
        profile, _ = Profile.objects.get_or_create(user=user)
        total_sale_amount = product.sale_price * qty
        income = (product.sale_price - product.purchase_price) * qty
        profile.total_sales_amount += total_sale_amount
        profile.total_income += income
        profile.save()
