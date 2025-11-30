from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from .models import User
from .forms import UserCreationForm
from .models import Province, District
from .models import Municipality


class UserAdmin(BaseUserAdmin):
    add_form = UserCreationForm
    list_display = ('email', 'full_name', 'role', 'is_staff', 'github_username')
    list_filter = ('role', 'is_staff')
    fieldsets = (
        (None, {'fields': ('email', 'password')}),
        ('Personal info', {'fields': ('full_name', 'role', 'github_username')}),
        ('Permissions', {'fields': ('is_staff', 'is_superuser', 'groups')}),
    )
    add_fieldsets = (
        (None, {
            'classes': ('wide',),
            'fields': ('email', 'full_name', 'role', 'github_username', 'password1', 'password2'),
        }),
    )
    search_fields = ('email', 'full_name')
    ordering = ('email',)
    filter_horizontal = ('groups',)


admin.site.register(User, UserAdmin)


@admin.register(Province)
class ProvinceAdmin(admin.ModelAdmin):
    list_display = ('name',)


@admin.register(District)
class DistrictAdmin(admin.ModelAdmin):
    list_display = ('name', 'province')
    list_filter = ('province',)


@admin.register(Municipality)
class MunicipalityAdmin(admin.ModelAdmin):
    list_display = ('name', 'district')
    list_filter = ('district__province', 'district')

    change_list_template = 'admin/users/municipality_changelist.html'

    def get_urls(self):
        from django.urls import path
        urls = super().get_urls()
        custom_urls = [
            path('import-csv/', self.admin_site.admin_view(self.import_csv), name='users_municipality_import_csv'),
        ]
        return custom_urls + urls

    def import_csv(self, request):
        """Admin view to upload a CSV of municipalities (district,municipality)."""
        from django.shortcuts import redirect
        from django.template.response import TemplateResponse
        from django.contrib import messages
        import csv
        import io

        context = dict(
            self.admin_site.each_context(request),
            opts=self.model._meta,
        )

        if request.method == 'POST':
            csv_file = request.FILES.get('csv_file')
            create_districts = bool(request.POST.get('create_districts'))
            delimiter = request.POST.get('delimiter') or ','

            if not csv_file:
                messages.error(request, 'No file uploaded.')
                return redirect('..')

            try:
                text = io.TextIOWrapper(csv_file.file, encoding='utf-8')
                reader = csv.reader(text, delimiter=delimiter)
            except Exception as e:
                messages.error(request, f'Failed to read uploaded file: {e}')
                return redirect('..')

            created = 0
            skipped = 0
            errors = 0
            for i, row in enumerate(reader, start=1):
                if not row or len(row) < 2:
                    skipped += 1
                    continue
                district_name = row[0].strip()
                muni_name = row[1].strip()
                if not district_name or not muni_name:
                    skipped += 1
                    continue

                district = District.objects.filter(name__iexact=district_name).first()
                if not district:
                    if create_districts:
                        district = District.objects.create(name=district_name)
                    else:
                        skipped += 1
                        continue

                exists = Municipality.objects.filter(name__iexact=muni_name, district=district).exists()
                if exists:
                    skipped += 1
                    continue

                try:
                    Municipality.objects.create(name=muni_name, district=district)
                    created += 1
                except Exception:
                    errors += 1
                    continue

            messages.success(request, f'Import complete: created={created}, skipped={skipped}, errors={errors}')
            return redirect('..')

        # GET: render upload form
        return TemplateResponse(request, 'admin/users/municipality_import.html', context)
