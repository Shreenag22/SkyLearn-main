from django.contrib import admin
from django.contrib.auth.models import Group
from .models import UploadVideo

from .models import Program, Course, CourseAllocation, Upload
from modeltranslation.admin import TranslationAdmin

class ProgramAdmin(TranslationAdmin):
    pass
class CourseAdmin(TranslationAdmin):
    pass
class UploadAdmin(TranslationAdmin):
    pass



class UploadVideoAdmin(admin.ModelAdmin):
    list_display = ('title', 'course', 'timestamp')
    prepopulated_fields = {'slug': ('title',)}

admin.site.register(UploadVideo, UploadVideoAdmin)


admin.site.register(Program, ProgramAdmin)
admin.site.register(Course, CourseAdmin)
admin.site.register(CourseAllocation)
admin.site.register(Upload, UploadAdmin)
