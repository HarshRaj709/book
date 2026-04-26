from rest_framework import serializers
from books.models import Book, Review
from django.db.models import Avg

class ReviewSerializer(serializers.ModelSerializer):
    book = serializers.CharField(source='book.title',write_only=True)  
    
    class Meta:
        model = Review  
        fields = ['book', 'user', 'rating', 'comment']

class BookSerializer(serializers.ModelSerializer):
    created_by = serializers.CharField(source='created_by.username')
    avg_rating = serializers.SerializerMethodField()
    # reviews = serializers.StringRelatedField(many=True)
    # reviews = serializers.HyperlinkedRelatedField(many=True,read_only=True,view_name='review-detail')
    # reviews = serializers.PrimaryKeyRelatedField(many=True, read_only=True)
    reviews = ReviewSerializer(read_only=True, many=True)  
    class Meta:
        model = Book  
        fields = ['title', 'author','description', 'published_date','created_by','avg_rating','reviews']  

    def get_avg_rating(self,obj):
        avg_rating = obj.reviews.aggregate(avg=Avg("rating"))["avg"]
        return avg_rating
    
    def to_representation(self, instance):
        data = super().to_representation(instance)
        data['total_reviews'] = instance.reviews.count()  
        return data