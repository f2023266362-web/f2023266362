from itertools import groupby

from django.shortcuts import render

from bio.models import Bio
from education.models import Education
from experience.models import Experience
from projects.models import Project
from skills.models import Skill


def index(request):
    skills = Skill.objects.all()
    skill_groups = [
        {"name": category, "skills": list(items)}
        for category, items in groupby(skills, key=lambda skill: skill.get_category_display())
    ]

    return render(request, "index.html", {
        "bio": Bio.get_current(),
        "education": Education.objects.all(),
        "skill_groups": skill_groups,
        "experience": Experience.objects.all(),
        "projects": Project.objects.all(),
    })
