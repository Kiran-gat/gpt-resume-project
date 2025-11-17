from django.urls import path
from .views import *
from .compat_views import resumes_alias, filter_alias

urlpatterns = [
    # Applicant API endpoints
    path('get-applicant-list/<uuid:job_u_id>/', ApplicantListAPI.as_view()),
    path('result/<uuid:job_u_id>/', ApplicantListAPI.as_view()),
    path('get-applicant-summary/<uuid:u_id>/', ApplicantSummaryAPI.as_view()),
    path('post-resume/', ResumeUploadAPI.as_view()),

    # Job API endpoints
    path('get-job-list/', JobListAPI.as_view()),
    path('post-job/', JobCreateAPI.as_view()),

    # Combined / helper endpoints
    path('post-resume-with-job/', ResumeUploadWithJobAPI.as_view()),
]

# Compatibility aliases for legacy frontend routes
urlpatterns += [
    path('resumes', resumes_alias),   # maps /api/resumes -> job list
    path('filter', filter_alias),     # maps /api/filter -> applicant list (if job_u_id provided) or job list
]
