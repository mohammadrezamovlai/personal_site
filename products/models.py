from django.db import models
from django.utils.translation import gettext_lazy as _

class Products(models.Model):
    title=models.CharField(_('title'),max_length=50)
    description=models.TextField(_('description'),blank=True)
    avatar=models.ImageField(_('avatar'),blank=True,upload_to='products')
    is_enable=models.BooleanField(_('is_enable'),blank=True)
    created_time=models.DateTimeField(_('created_time'),auto_now_add=True)
    update_time=models.DateTimeField(_('update_time'),auto_now=True)
    class Meta:
        db_table = 'products'
        verbose_name=_('product')
        verbose_name_plural=_('products')
