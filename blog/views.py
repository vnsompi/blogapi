from rest_framework import status
from rest_framework.response import Response
from rest_framework.decorators import api_view  
from . models import BlogPost
from .serializers import BlogPostSerializer
# Create your views here.

@api_view(['GET'])
def updateblog(request):
    pass


@api_view(['GET', 'POST'])
def home(request):
    if request.method == 'GET':
        posts = BlogPost.objects.all()
        serializer = BlogPostSerializer(posts, many=True)
        return Response(serializer.data)

    elif request.method == 'POST':
        serializer = BlogPostSerializer(data=request.data)
        # le blogSerializer va ici recevoir les données du POST puis il va les valider
        if serializer.is_valid():
            # par ici on va sauvegarder les données
            serializer.save()
            # ici on va retourner une réponse avec les données du serializer
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        # ici il va apres que le donnes soumises soient invalides et on ete cree
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    # ici on va gérer ll'erreur quand la validation n'a pas eu lieu


    # the function which is going to delete and update a blog post


    # Delete a blog post
@api_view(['DELETE'])
def deleteblog(request, pk):
       try:
           post = BlogPost.objects.get(pk=pk)
       except BlogPost.DoesNotExist:
           return Response({"error": "Blog post not found"}, status=status.HTTP_404_NOT_FOUND)

       if request.method == 'DELETE':
           post.delete()
           return Response(status=status.HTTP_204_NO_CONTENT)