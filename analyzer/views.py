from django.shortcuts import render

def index(request):
    context = {}

    if request.method == "POST":
        text = request.POST.get("text", "")

        chars = len(text)
        words = len(text.split())
        read_time = round(words / 3)

        context = {
            "chars": chars,
            "words": words,
            "read_time": read_time,
            "text": text
        }

    return render(request, "index.html", context)