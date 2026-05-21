from rest_framework.response import Response
from .serializers import RegisterSerializer
from rest_framework.permissions import IsAuthenticated
from django.shortcuts import get_object_or_404
from rest_framework.views import APIView
from .models import Books
from .serializers import BookSerializer
from .models import Review
from .serializers import ReviewSerializer


class BookListView(APIView):

    def get(self, request):

        books = Books.objects.all()

        serializer = BookSerializer(books, many=True)

        return Response(serializer.data)

    def post(self, request):

        if not request.user.is_staff:
            return Response({
                "error": "Admin only"
            })

        serializer = BookSerializer(data=request.data)

        if serializer.is_valid():
            serializer.save()

            return Response(serializer.data)

        return Response(serializer.errors)

class BookDetailView(APIView):

        def get(self, request, id):

            book = get_object_or_404(Books, id=id)

            serializer = BookSerializer(book)

            return Response(serializer.data)

        def put(self, request, id):

            if not request.user.is_staff:
                return Response({
                    "error": "Admin only"
                })

            book = get_object_or_404(Books, id=id)

            serializer = BookSerializer(
                book,
                data=request.data
            )

            if serializer.is_valid():
                serializer.save()

                return Response(serializer.data)

            return Response(serializer.errors)

        def delete(self, request, id):

            if not request.user.is_staff:
                return Response({
                    "error": "Admin only"
                })

            book = get_object_or_404(Books, id=id)

            book.delete()

            return Response({
                "message": "Book deleted successfully"
            })

class ReviewListView(APIView):
    def get(self, request, book_id):
        reviews = Review.objects.filter(book_id=book_id)
        serializer = ReviewSerializer(reviews, many=True)
        return Response(serializer.data)

    def post(self, request, book_id):
        data = request.data.copy()
        data['book'] = book_id
        data['user'] = request.user.id

        serializer = ReviewSerializer(data=data)

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)

        return Response(serializer.errors)

class RegisterView(APIView):

    def post(self, request):

        serializer = RegisterSerializer(data=request.data)

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)

        return Response(serializer.errors)

class ReviewDetailView(APIView):

    permission_classes = [IsAuthenticated]

    def put(self, request, id):

        review = get_object_or_404(Review, id=id)

        if review.user != request.user:
            return Response(
                {"error": "You can only edit your own review"}
            )

        serializer = ReviewSerializer(
            review,
            data=request.data
        )

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)

        return Response(serializer.errors)

    def delete(self, request, id):

        review = get_object_or_404(Review, id=id)

        if review.user != request.user:
            return Response(
                {"error": "You can only delete your own review"}
            )

        review.delete()

        return Response({
            "message": "Review deleted successfully"
        })

class ChangePasswordView(APIView):

    permission_classes = [IsAuthenticated]

    def post(self, request):

        user = request.user

        old_password = request.data.get('old_password')
        new_password = request.data.get('new_password')

        if not user.check_password(old_password):

            return Response({
                "error": "Wrong password"
            })

        user.set_password(new_password)

        user.save()

        return Response({
            "message": "Password changed successfully"
        })