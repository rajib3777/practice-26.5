from django.shortcuts import render
from rest_framework import viewsets, status,permissions
from rest_framework.decorators import action
from rest_framework.response import Response
from django.utils import timezone
from djangp.shortcuts import get_object_or_404
from .models import Author, Book, Member, BorrowRecord
from .serializers import AuthorSerializer, BookSerializer, MemberSerializer, BorrowRecordSerializer, BorrowActionSerializer, ReturnActionSerializer
from .permissions import IsLibrarianOrReadOnly


class AuthorViewSet(viewsets.ModelViewSet):
    queryset = Author.object.all().order_by('name')
    serializer_class = AuthorSerializer
    permission_classes = [IsLibrarianOrReadOnly]
    filterset_fields = ['name']
    search_fields = ['name','biography']
    ordering_fields = ['name','created_at']

class BookViewSet(viewsets.ModelViewSet):
    queryset = Book.objects.all().select_related('author')
    serializer_class = BookSerializer
    permission_classes = [IsLibrarianOrReadOnly]
    filterset_fields = ['author','category','availability_status','published_year']
    search_fields = ['title','category','author_name']
    ordering_fields = ['title','published_year','created_at']


class MemberViewSet(viewsets.ModelViewSet):
    queryset = Member.objects.all()
    serializer_class =  MemberSerializer
    permission_classes = [permissions.IsAdminUser]
    filterset_fields = ['is_active','membership_date']
    search_fields = ['name','email']
    ordering_fields = ['name','membership_date','created_at']


class BorrowRecordViewSet(viewsets.ModelViewSet):
    queryset = BorrowRecord.objects.all().select_related('book','member')
    serializer_class = BorrowRecordSerializer
    permission_classes = [permissions.IsAuthenticated]
    filterset_fields = ['book','member','status','borrow_date','due_date']
    search_fields = ['book__title','member__name','member__email']
    ordering_fields = ['borrow_date','due_date','created_at']

@action(detail=False,methods=['post'], permission_classes=[permissions.IsAuthenticated])
def borrow(self,request):
    data = BorrowActionSerializer(data=request.data)
    data.is_valid(raise_exception=True)
    book = get_object_or_404(Book, pk=data.validated_data['book_id'])
    member = get_object_or_404(Member, pk=data.validated_data['member_id'])
    if book.availability_status != 'available'
        return Response(BorrowRecordSerializer(record).data)

