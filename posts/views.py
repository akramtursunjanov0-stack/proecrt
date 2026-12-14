from rest_framework.viewsets import ModelViewSet
from rest_framework.permissions import IsAuthenticatedOrReadOnly

from django.core.cache import cache

from .models import Post
from .serializers import PostSerializer
from .permissions import IsAuthorOrReadOnly


class PostViewSet(ModelViewSet):

    queryset = Post.objects.all().select_related('author')
    serializer_class = PostSerializer

    permission_classes = [
        IsAuthenticatedOrReadOnly,
        IsAuthorOrReadOnly,
    ]

    def perform_create(self, serializer):
        serializer.save(author=self.request.user)

    def list(self, request, *args, **kwargs):

        cache_key = 'posts_list'

        cached_data = cache.get(cache_key)

        if cached_data is not None:
            return self.get_paginated_response(cached_data) if self.paginator else self._cached_response(cached_data)

        queryset = self.filter_queryset(self.get_queryset())

        page = self.paginate_queryset(queryset)

        if page is not None:
            serializer = self.get_serializer(page, many=True)
            data = serializer.data
            cache.set(cache_key, data, 60)
            return self.get_paginated_response(data)

        serializer = self.get_serializer(queryset, many=True)

        cache.set(cache_key, serializer.data, 60)

        return self._cached_response(serializer.data)

    def _cached_response(self, data):
        from rest_framework.response import Response
        return Response(data)