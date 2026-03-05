from django.shortcuts import render, get_object_or_404
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from rest_framework.generics import (
    ListAPIView, CreateAPIView, RetrieveAPIView, 
    UpdateAPIView, DestroyAPIView   
)

from app.product.serializers import (
    CategorySerializers, TypesSerializers,
    ProductSerializer, ProductCreateSerializers
)
from app.product.models import Category, Types, Product


# Category CRUD функциональные view
@api_view(['GET', 'POST'])
def category_list_create(request):
    """
    GET: Получить список всех категорий
    POST: Создать новую категорию
    """
    if request.method == 'GET':
        categories = Category.objects.all()
        serializer = CategorySerializers(categories, many=True)
        return Response(serializer.data)
    
    elif request.method == 'POST':
        serializer = CategorySerializers(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['GET', 'PUT', 'DELETE'])
def category_detail(request, pk):
    """
    GET: Получить категорию по ID
    PUT: Обновить категорию по ID
    DELETE: Удалить категорию по ID
    """
    category = get_object_or_404(Category, pk=pk)
    
    if request.method == 'GET':
        serializer = CategorySerializers(category)
        return Response(serializer.data)
    
    elif request.method == 'PUT':
        serializer = CategorySerializers(category, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    elif request.method == 'DELETE':
        category.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)


# Types CRUD функциональные view
@api_view(['GET', 'POST'])
def type_list_create(request):
    """
    GET: Получить список всех типов
    POST: Создать новый тип
    """
    if request.method == 'GET':
        types = Types.objects.all()
        serializer = TypesSerializers(types, many=True)
        return Response(serializer.data)
    
    elif request.method == 'POST':
        serializer = TypesSerializers(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['GET', 'PUT', 'DELETE'])
def type_detail(request, pk):
    """
    GET: Получить тип по ID
    PUT: Обновить тип по ID
    DELETE: Удалить тип по ID
    """
    type_obj = get_object_or_404(Types, pk=pk)
    
    if request.method == 'GET':
        serializer = TypesSerializers(type_obj)
        return Response(serializer.data)
    
    elif request.method == 'PUT':
        serializer = TypesSerializers(type_obj, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    elif request.method == 'DELETE':
        type_obj.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)


# Product CRUD (оставляем классовые view для продуктов)
class ProductAPIView(ListAPIView):
    queryset = Product.objects.all().prefetch_related("images")
    serializer_class = ProductSerializer

    def get_serializer_context(self):
        ctx = super().get_serializer_context()
        ctx["request"] = self.request
        return ctx

class ProductCreateAPIView(CreateAPIView):
    queryset = Product.objects.all()
    serializer_class = ProductCreateSerializers

class ProductRetrieveAPIView(RetrieveAPIView):
    queryset = Product.objects.all().prefetch_related("images")
    serializer_class = ProductSerializer

    lookup_field = "uuid"
    lookup_url_kwarg = "uuid"

    def get_serializer_context(self):
        ctx = super().get_serializer_context()
        ctx["request"] = self.request
        return ctx

class ProductUpdateAPIView(UpdateAPIView):
    queryset = Product.objects.all()
    serializer_class = ProductCreateSerializers

    lookup_field = "uuid"
    lookup_url_kwarg = "uuid"

class ProductDeleteAPIView(DestroyAPIView):
    queryset = Product.objects.all()

    lookup_field = "uuid"
    lookup_url_kwarg = "uuid"
