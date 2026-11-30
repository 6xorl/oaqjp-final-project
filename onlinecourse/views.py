from django.shortcuts import render


def submit(request, course_id):
    return render(request, 'onlinecourse/exam_result_bootstrap.html', {'course_id': course_id})


def show_exam_result(request, course_id, submission_id):
    return render(request, 'onlinecourse/exam_result_bootstrap.html', {'course_id': course_id, 'submission_id': submission_id})
