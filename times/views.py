from django.shortcuts import render
from .models import Team


def team_list(request):
    teams = Team.objects.all().order_by('name')
    return render(request, 'times/team_list.html', {'teams': teams})
