from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from .models import *
from django.contrib.auth.decorators import login_required
from .serializer import PostSerializer
from django.contrib.auth.models import User



# @api_view(['POST'])
# @login_required
# def post_create(request):
#     serializer = PostSerializer(data=request.data)
#     if serializer.is_valid():
#         serializer.save(user=request.user)
#         return Response(serializer.data, status=status.HTTP_200_OK)
#     return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)



@api_view(['POST'])
@login_required
def post_create(request):
    title = request.data.get("title")
    if not title:
        return Response({'message': 'title not found'}, status=status.HTTP_404_NOT_FOUND)
    Post.objects.create(user=request.user, title=title)
    return Response({"messaeg": "task is created"}, status=status.HTTP_200_OK)



@api_view(['PUT', 'PUTCH'])
@login_required
def post_update(request, pk):
    post = Post.objects.filter(id=pk, user=request.user).first()
    if not post:
        return Response({'error':'post not found'}, status=status.HTTP_404_NOT_FOUND)
    serializer = PostSerializer(post, data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data, status=status.HTTP_200_OK)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)