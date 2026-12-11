from django.contrib import admin, messages
from .models import BloodRequest, BloodStock, Donor


@admin.register(Donor)
class DonorAdmin(admin.ModelAdmin):
    list_display = ("full_name", "blood_group", "city", "phone", "available")
    list_filter = ("blood_group", "available", "city")
    search_fields = ("full_name", "city", "phone")


@admin.register(BloodStock)
class BloodStockAdmin(admin.ModelAdmin):
    list_display = ("blood_group", "units")
    list_editable = ("units",)


@admin.register(BloodRequest)
class BloodRequestAdmin(admin.ModelAdmin):
    list_display = ("patient_name", "blood_group", "units", "hospital", "city", "status", "created")
    list_filter = ("status", "blood_group")
    search_fields = ("patient_name", "hospital", "city")
    actions = ["approve", "reject"]

    @admin.action(description="Approve selected requests (deducts stock)")
    def approve(self, request, queryset):
        for req in queryset.filter(status="Pending"):
            stock, _ = BloodStock.objects.get_or_create(blood_group=req.blood_group)
            if stock.units >= req.units:
                stock.units -= req.units
                stock.save()
                req.status = "Approved"
                req.save()
            else:
                self.message_user(
                    request,
                    f"Not enough {req.blood_group} stock for {req.patient_name} "
                    f"(have {stock.units}, need {req.units}).",
                    messages.WARNING,
                )

    @admin.action(description="Reject selected requests")
    def reject(self, request, queryset):
        queryset.filter(status="Pending").update(status="Rejected")
