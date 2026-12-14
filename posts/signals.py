from django.db.models.signals import post_save, post_delete
from django.dispatch import receiver
from django.core.cache import cache
from django.db import transaction

from .models import Post


@receiver(post_save, sender=Post)
@receiver(post_delete, sender=Post)
def clear_posts_cache(sender, instance, **kwargs):

    transaction.on_commit(
        lambda: cache.delete('posts_list')
    )