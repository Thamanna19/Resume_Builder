from django.shortcuts import render, redirect
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth import login
from django.core.files.storage import FileSystemStorage


# Home
def home(request):
    return render(request, "resume_app/home.html")


# Login
def login_view(request):
    form = AuthenticationForm()

    if request.method == "POST":
        form = AuthenticationForm(data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect('dashboard')

    return render(request, "resume_app/login.html", {"form": form})


# Dashboard
def dashboard(request):
    return render(request, "resume_app/dashboard.html")


# Resume Form + Template Rendering
def resume_form(request):
    selected_template = request.GET.get("template", "template1")

    if request.method == "POST":
        selected_template = request.POST.get("template", "template1")

        # ✅ HANDLE IMAGE UPLOAD
        image = request.FILES.get("profile_image")
        image_url = None

        if image:
            fs = FileSystemStorage()
            filename = fs.save(image.name, image)
            image_url = fs.url(filename)

        # ✅ CONTEXT DATA
        context = {
            "name": request.POST.get("name"),
            "role": request.POST.get("role"),
            "email": request.POST.get("email"),
            "phone": request.POST.get("phone"),
            "address": request.POST.get("address"),
            "website": request.POST.get("website"),

            "summary": request.POST.get("summary"),

            # 👇 IMAGE
            "profile_image": image_url,

            # Education
            "edu1_degree": request.POST.get("edu1_degree"),
            "edu1_college": request.POST.get("edu1_college"),
            "edu1_year": request.POST.get("edu1_year"),

            "edu2_degree": request.POST.get("edu2_degree"),
            "edu2_college": request.POST.get("edu2_college"),
            "edu2_year": request.POST.get("edu2_year"),

            # Skills
            "skill1": request.POST.get("skill1"),
            "skill2": request.POST.get("skill2"),
            "skill3": request.POST.get("skill3"),
            "skill4": request.POST.get("skill4"),

            # Languages
            "lang1": request.POST.get("lang1"),
            "lang2": request.POST.get("lang2"),
            "lang3": request.POST.get("lang3"),

            # Experience - Job 1
            "job1_company": request.POST.get("job1_company"),
            "job1_role": request.POST.get("job1_role"),
            "job1_year": request.POST.get("job1_year"),
            "job1_point1": request.POST.get("job1_point1"),
            "job1_point2": request.POST.get("job1_point2"),

            # Job 2
            "job2_company": request.POST.get("job2_company"),
            "job2_role": request.POST.get("job2_role"),
            "job2_year": request.POST.get("job2_year"),
            "job2_point1": request.POST.get("job2_point1"),
            "job2_point2": request.POST.get("job2_point2"),

            # Job 3
            "job3_company": request.POST.get("job3_company"),
            "job3_role": request.POST.get("job3_role"),
            "job3_year": request.POST.get("job3_year"),
            "job3_point1": request.POST.get("job3_point1"),
            "job3_point2": request.POST.get("job3_point2"),
        }

        # ✅ RENDER SELECTED TEMPLATE
        return render(request, f"resume_app/{selected_template}.html", context)

    return render(request, "resume_app/resume_form.html", {
        "template": selected_template
    })