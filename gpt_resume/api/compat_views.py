import json
from django.http import HttpRequest, HttpResponse
from django.views.decorators.csrf import csrf_exempt
from .views import JobListAPI, ApplicantListAPI

@csrf_exempt
def resumes_alias(request: HttpRequest) -> HttpResponse:
    """Compatibility endpoint for legacy frontend '/api/resumes' -> returns job list"""
    return JobListAPI.as_view()(request)

@csrf_exempt
def filter_alias(request: HttpRequest) -> HttpResponse:
    """
    Compatibility endpoint for legacy frontend '/api/filter'
    - If POST JSON or query param contains 'job_u_id' -> delegate to ApplicantListAPI
    - Otherwise return JobListAPI as a sensible fallback
    """
    job_u_id = None
    if request.method == "POST":
        try:
            body = json.loads(request.body or b"{}")
            job_u_id = body.get("job_u_id")
        except Exception:
            pass

    if not job_u_id:
        job_u_id = request.GET.get("job_u_id")

    if job_u_id:
        return ApplicantListAPI.as_view()(request, job_u_id=job_u_id)

    return JobListAPI.as_view()(request)
