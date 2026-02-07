from django.contrib import admin
from .models import (
    UserRegister, AdminUser, Quiz, Question, Option, Student, Attempt, Answer
)

class OptionInline(admin.TabularInline):
    model = Option
    extra = 2  # show 2 empty option fields


class QuestionAdmin(admin.ModelAdmin):
    inlines = [OptionInline]
    list_display = ('text', 'quiz')


class QuizAdmin(admin.ModelAdmin):
    list_display = ('title', 'created_by', 'created_at')


class AttemptAdmin(admin.ModelAdmin):
    list_display = ('student', 'quiz', 'score', 'completed', 'date_attempted')


admin.site.register(UserRegister)
admin.site.register(AdminUser)
admin.site.register(Quiz, QuizAdmin)
admin.site.register(Question, QuestionAdmin)
admin.site.register(Student)
admin.site.register(Attempt, AttemptAdmin)
admin.site.register(Answer)
