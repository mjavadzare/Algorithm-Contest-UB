from django.views.generic import (
    ListView,
    CreateView,
)
from django.urls import reverse_lazy
from django.contrib.messages.views import SuccessMessageMixin
from django.contrib import messages

from .models import Contact, Team, ViewCount
from blog.models import Post


# Create your views here.

view_count = 0

class IndexView(ListView):
    model = Team
    template_name = "website/index.html"
    context_object_name = "teams"

    def get_queryset(self):
        return self.model.objects.all()

    def get_context_data(self, **kwargs):
        context = super(IndexView, self).get_context_data(**kwargs)
        posts = Post.objects.all().order_by("-created_date")[:6]

        # دریافت یا ایجاد رکورد ViewCount
        view_count, created = ViewCount.objects.get_or_create(id=1)

        # افزایش تعداد بازدید
        if not self.request.session.get('has_visited', False):
            view_count.count += 1
            view_count.save()
            self.request.session['has_visited'] = True

        context.update(
            {
                "posts": posts,
                "view_count": view_count.count
            }
        )
        return context


class CreateTeam(SuccessMessageMixin, CreateView):
    model = Team
    template_name = "website/register.html"
    success_url = reverse_lazy("website:success")
    
    fields = [
        "team_name",
        "university",
        "language",
        # person 1
        "first_name1",
        "last_name1",
        "gender1",
        "phone1",
        "email1",
        "education1",
        "major1",
        "student_number1",
        # person 2
        "first_name2",
        "last_name2",
        "gender2",
        "phone2",
        "email2",
        "education2",
        "major2",
        "student_number2",
        # person 3
        "first_name3",
        "last_name3",
        "gender3",
        "phone3",
        "email3",
        "education3",
        "major3",
        "student_number3",
        "agree",
    ]
    success_message = "درخواست ثبت نام شما با موفقت ثبت شد.\nثبت نهایی پس از تایید پرداخت هزینه توسط دبیر‌اجرایی انجام میشود و نتیجه از طریق ایمیل و شماره تلفن اعضا اعلام خواهد شد."
    def form_valid(self, form):
        return super().form_valid(form)
    
    def form_invalid(self, form):
        messages.error(self.request, "خطا در ارسال فرم. لطفاً اطلاعات را بررسی کنید.")
        return super().form_invalid(form)


class SponserView(ListView):

    model = Team
    template_name = "website/sponser.html"
    context_object_name = "teams"

    def get_queryset(self):
        # return all the Team objects
        return self.model.objects.all()
        

class SuccessView(ListView):
    model = Team
    template_name = "website/successful.html"
    context_object_name = "teams"


class ContactView(CreateView):
    model = Contact
    template_name = "website/contact.html"
    success_url = reverse_lazy("website:index")
    # form_class = CreateContactForm
    fields = [
        "name",
        "email",
        "subject",
        "message",
    ]

    def form_valid(self, form):
        return super().form_valid(form)

class TermsView(ListView):

    model = Team
    template_name = "website/terms.html"
    context_object_name = "teams"

    def get_queryset(self):
        # return all the Team objects
        return self.model.objects.all()
        
        
class CountdownView(ListView):

    model = Team
    template_name = "website/countdown.html"
    context_object_name = "teams"

    def get_queryset(self):
        # return all the Team objects
        return self.model.objects.all()
        


import openpyxl
from django.http import HttpResponse
from .models import Team


def export_teams_to_excel(request):
    # ایجاد فایل اکسل
    workbook = openpyxl.Workbook()
    sheet = workbook.active
    sheet.title = "Teams"

    # عناوین ستون‌ها
    sheet.append([
        "Team Name", "University", "Language", "Agree",
        "Member1 First Name", "Member1 Last Name", "Member1 Gender", "Member1 Phone", "Member1 Email", "Member1 Education", "Member1 Major", "Member1 Student Number",
        "Member2 First Name", "Member2 Last Name", "Member2 Gender", "Member2 Phone", "Member2 Email", "Member2 Education", "Member2 Major", "Member2 Student Number",
        "Member3 First Name", "Member3 Last Name", "Member3 Gender", "Member3 Phone", "Member3 Email", "Member3 Education", "Member3 Major", "Member3 Student Number",
    ])

    # اضافه کردن داده‌ها
    for team in Team.objects.all():
        sheet.append([
            team.team_name,
            team.university or "",
            team.language,
            "Yes" if team.agree else "No",
            # اطلاعات عضو اول
            team.first_name1, team.last_name1, team.get_gender1_display() if team.gender1 else "", team.phone1, team.email1, team.get_education1_display() if team.education1 else "", team.major1, team.student_number1,
            # اطلاعات عضو دوم
            team.first_name2 or "", team.last_name2 or "", team.get_gender2_display() if team.gender2 else "", team.phone2 or "", team.email2 or "", team.get_education2_display() if team.education2 else "", team.major2 or "", team.student_number2 or "",
            # اطلاعات عضو سوم
            team.first_name3 or "", team.last_name3 or "", team.get_gender3_display() if team.gender3 else "", team.phone3 or "", team.email3 or "", team.get_education3_display() if team.education3 else "", team.major3 or "", team.student_number3 or "",
        ])

    # تنظیم پاسخ HTTP برای دانلود فایل
    response = HttpResponse(content_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet")
    response["Content-Disposition"] = 'attachment; filename="teams_data.xlsx"'
    workbook.save(response)
    return response

    