from rest_framework.views import APIView
from rest_framework.response import Response
from .models import Book
from .serializers import BookSerializers

class BookView(APIView):

    def get(self, request):
        books = Book.objects.all()
        serializer = BookSerializers(books, many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = BookSerializers(data=request.data)

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)

        return Response(serializer.errors)

# Create your views here.
