from rest_framework.viewsets import ModelViewSet
from rest_framework.decorators import action
from rest_framework.response import Response
from django.db.models import Q
from .models import Recipe, Like, Bookmark, Comment
from .serializers import RecipeSerializer, CommentSerializer


class RecipeViewSet(ModelViewSet):

    queryset = Recipe.objects.all()
    serializer_class = RecipeSerializer

    def get_queryset(self):

        queryset = Recipe.objects.all()

        cuisine = self.request.query_params.get('cuisine')
        diet = self.request.query_params.get('diet')
        search = self.request.query_params.get('search')

        if cuisine:
            queryset = queryset.filter(cuisine=cuisine)

        if diet:
            queryset = queryset.filter(diet=diet)

        if search:
            queryset = queryset.filter(
                Q(title__icontains=search) |
                Q(description__icontains=search)
            )

        return queryset

    @action(detail=True, methods=['post'])
    def like(self, request, pk=None):

        recipe = self.get_object()
        Like.objects.create(user=request.user, recipe=recipe)

        return Response({"message": "Recipe liked"})


    @action(detail=True, methods=['post'])
    def bookmark(self, request, pk=None):

        recipe = self.get_object()
        Bookmark.objects.create(user=request.user, recipe=recipe)

        return Response({"message": "Recipe bookmarked"})


    @action(detail=True, methods=['post'])
    def comment(self, request, pk=None):

        recipe = self.get_object()
        text = request.data.get("text")

        Comment.objects.create(
            user=request.user,
            recipe=recipe,
            text=text
        )

        return Response({"message": "Comment added"})