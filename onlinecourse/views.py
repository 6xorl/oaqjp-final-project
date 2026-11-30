from django.shortcuts import render, get_object_or_404
from .models import Course, Enrollment, Question, Choice, Submission


def submit(request, course_id):
    course = get_object_or_404(Course, pk=course_id)
    enrollment = Enrollment.objects.filter(course=course).first()
    submission = Submission.objects.create(enrollment=enrollment)
    selected_ids = []
    for key in request.POST:
        if key.startswith('choice'):
            choice_id = int(request.POST[key])
            selected_ids.append(choice_id)
            submission.choices.add(get_object_or_404(Choice, pk=choice_id))
    submission.save()
    return show_exam_result(request, course_id, submission.id)


def show_exam_result(request, course_id, submission_id):
    course = get_object_or_404(Course, pk=course_id)
    submission = get_object_or_404(Submission, pk=submission_id)
    selected_ids = list(submission.choices.values_list('id', flat=True))
    total_grade = 0
    possible_grade = 0
    for question in Question.objects.filter(lesson__course=course):
        possible_grade += question.grade
        if question.is_get_score(selected_ids):
            total_grade += question.grade
    grade = int((total_grade / possible_grade) * 100) if possible_grade > 0 else 100
    context = {
        'course': course,
        'selected_ids': selected_ids,
        'grade': grade
    }
    return render(request, 'onlinecourse/exam_result_bootstrap.html', context)
