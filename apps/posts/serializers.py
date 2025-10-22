from rest_framework import serializers
from apps.posts.models import FollowModel, AuthorModel
from apps.posts.models import PostModel, CommentModel


class PostModelSerializer(serializers.ModelSerializer):

    class Meta:
        model = PostModel
        fields = ['id','message','created_at']
        extra_kwargs = ['is_active']


    def validate(self, attrs):
        post_message = attrs.get('message')
        if len(post_message) < 10:
            raise serializers.ValidationError("Message must be at least 10 characters long")
        return attrs


class FollowerSerializer(serializers.ModelSerializer):
    class Meta:
        model = FollowModel
        fields = ['id', 'follower', 'following', 'followed_at']
        extra_kwargs = {
            'followed_at': {'read_only': True}
        }


class AuthorSerializer(serializers.ModelSerializer):
    username = serializers.CharField(source='user.username',read_only=True)
    email = serializers.EmailField(source='user.username',read_only=True)
    posts = PostModelSerializer(many=True,read_only=True)
    followers = serializers.SerializerMethodField(many=True,read_only=True)
    following = serializers.SerializerMethodField(many=True,read_only=True)

    class Meta:
        model = AuthorModel
        fields = ['id','username','email','avatar','posts','followers','following','created_at','updated_at']
        extra_kwargs = ['is_active']

    @staticmethod
    def get_followers(obj):
        for follow in obj.followers.all():
            return follow.user.username
        return None

    @staticmethod
    def get_following(obj):
        for follow in obj.following.all():
            return follow.user.username
        return None


class CommentSerializer(serializers.ModelSerializer):
    author = AuthorSerializer(read_only=True)
    post = PostModelSerializer(many=True,read_only=True)

    class Meta:
        model = CommentModel
        fields = ['id','author','post','text','is_approved']
        extra_kwargs = ['is_active']

    @staticmethod
    def validate_text(value):
        if len(value.strip()) < 3:
            raise serializers.ValidationError("The comment must be at least 3 characters long")
        return value


class PostUpdateSerializer(serializers.ModelSerializer):
    class Meta:
        model = PostModel
        fields = ['id', 'message', 'is_published']

    @staticmethod
    def validate_message(value):
        if not value.strip():
            raise serializers.ValidationError("Message must not be empty")
        return value


class CommentUpdateSerializer(serializers.ModelSerializer):
    class Meta:
        model = CommentModel
        fields = ['id', 'text', 'is_approved']

    @staticmethod
    def validate_text(value):
        if not value.strip():
            raise serializers.ValidationError("Comment can not be empty")
        return value