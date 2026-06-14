# from urllib.request import HTTPPasswordMgr
#
# from django.shortcuts import render
# from django.http import HttpResponse
#
# def home(request):
#     return HttpResponse("Мой трекер привычек")
#
# def home(request):
#     return render(request, 'habit/home.html')


from django.shortcuts import render, redirect, get_object_or_404
from .models import Habit

def home(request):
    if request.method == "POST":
        title = request.POST.get("title")
        if title:
            Habit.objects.create(title=title)
        return redirect("home")

    habits = Habit.objects.all()
    return render(request, "habit/home.html", {"habits": habits})


def delete_habit(request, pk):
    habit = get_object_or_404(Habit, id=pk)
    habit.delete()
    return redirect("home")