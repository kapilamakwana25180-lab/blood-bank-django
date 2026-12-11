from django.contrib import messages
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect

from .forms import DonorForm, RequestForm, SignupForm
from .models import BLOOD_GROUPS, BloodRequest, BloodStock, Donor


def home(request):
    for group, _ in BLOOD_GROUPS:
        BloodStock.objects.get_or_create(blood_group=group)
    return render(request, "core/home.html", {
        "stock": BloodStock.objects.all(),
        "donor_count": Donor.objects.count(),
    })


def signup(request):
    form = SignupForm(request.POST or None)
    if form.is_valid():
        login(request, form.save())
        messages.success(request, "Account created. Register as a donor or request blood.")
        return redirect("home")
    return render(request, "registration/signup.html", {"form": form})


def donor_list(request):
    donors = Donor.objects.filter(available=True)
    group = request.GET.get("group", "")
    city = request.GET.get("city", "").strip()
    if group:
        donors = donors.filter(blood_group=group)
    if city:
        donors = donors.filter(city__icontains=city)
    return render(request, "core/donor_list.html", {
        "donors": donors, "groups": BLOOD_GROUPS, "group": group, "city": city,
    })


@login_required
def donor_register(request):
    existing = Donor.objects.filter(user=request.user).first()
    form = DonorForm(request.POST or None, instance=existing)
    if form.is_valid():
        donor = form.save(commit=False)
        donor.user = request.user
        donor.save()
        messages.success(request, "Your donor profile is saved.")
        return redirect("donors")
    return render(request, "core/form.html", {
        "form": form, "title": "Donor profile" if existing else "Become a donor",
        "button": "Save profile",
    })


@login_required
def request_create(request):
    form = RequestForm(request.POST or None)
    if form.is_valid():
        blood_request = form.save(commit=False)
        blood_request.requester = request.user
        blood_request.save()
        messages.success(request, "Request sent. The blood bank will review it.")
        return redirect("my_requests")
    return render(request, "core/form.html", {
        "form": form, "title": "Request blood", "button": "Send request",
    })


@login_required
def my_requests(request):
    return render(request, "core/my_requests.html", {
        "requests": BloodRequest.objects.filter(requester=request.user),
    })
