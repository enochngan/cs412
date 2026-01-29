# File: views.py
# Author: Enoch Ngan (engan@bu.edu), 01/29/2026
# Description: Defines the view functions for the Django app, holding all
# view functions for different URL pages.

from django.shortcuts import render
from django.http import HttpRequest, HttpResponse
import random

# list of Nelson Mandela quotes
quotes = [
    "Education is the most powerful weapon which you can use to change the world.",
    "When a man is denied the right to live the life he believes in, he has no choice but to become an outlaw.",
    "I learned that courage was not the absence of fear, but the triumph over it. The brave man is not he who does not feel afraid, but he who conquers that fear."
]

# list of Nelson Mandela images
images = [
    "https://upload.wikimedia.org/wikipedia/commons/0/02/Nelson_Mandela_1994.jpg",
    "https://i0.wp.com/www.culturetype.com/wp-content/uploads/2013/12/mandela.png?ssl=1",
    "https://cdn.britannica.com/67/75567-050-4EBBE84D/Nelson-Mandela.jpg",
]

# Create your views here.
def quote(request):
    '''Function to respond to the quotes page request'''

    template_name = "quotes/quote.html"
    context = {
        "quote": random.choice(quotes),
        "image": random.choice(images),
    }

    return render(request, template_name, context)

def about(request):
    '''Function to respond to the about page request'''

    template_name = "quotes/about.html"

    return render(request, template_name)

def show_all(request):
    '''Function to respond to the show_all page request'''

    template_name = "quotes/show_all.html"
    context = {
        "quotes": quotes,
        "images": images,
    }

    return render(request, template_name, context)