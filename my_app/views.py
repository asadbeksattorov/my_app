from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.

def first_view(request):
    html="""
    <h1> Birinchi view </h1>
    <h2> assalomu alaykum </h2>
    <a href="second/"> second page >>> </a>
    """

    return HttpResponse(html)

def second_view(request):
    html="""
    <h1> Ikkinchi view </h1>
    <h2> hello  </h2>
    <a href="../">  <<< first page  </a>
    """
    return HttpResponse(html)

def pages(request,page):
    if page=="kompyuterlar":
        html="""
        <p>bu kompyuterlar haqida</p>
        <a href="../">  <<< first page  </a>
        """

    elif page=="telefonlar":
        html="""
        <p>bu telefonlar haqida</p>
        <a href="../">  <<< first page  </a>
        """
    else:
        html=f"""
        {page} page
        <a href="../">  <<< first page  </a>
        """
    return HttpResponse(html)