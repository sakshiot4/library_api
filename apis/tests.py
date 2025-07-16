from django.test import TestCase
from rest_framework.test import APITestCase
from rest_framework import status
from django.urls import reverse

from books.models import Book
# Create your tests here.

class APITests(APITestCase):
    @classmethod
    def setUpTestData(cls):
        # Create a sample book for testing
        cls.book = Book.objects.create(
            title = "Django for Beginners",
            subtitle = "A Complete Guide to Django",
            author = "William S. Vincent",
            isbn = "9781735467207"
        )
    
    def test_api_listview(self):
        response = self.client.get(reverse('book_api'))
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(Book.objects.count(), 1)
        self.assertContains(response, self.book)


