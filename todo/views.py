from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.utils.decorators import method_decorator
import json

from .models import Task


# Get all tasks
@csrf_exempt
def get_tasks(request):
    if request.method == "GET":
        tasks = Task.objects.all().values()

        if not tasks:
            return JsonResponse({
                "message": "No tasks found",
                "tasks": []
            })

        return JsonResponse(list(tasks), safe=False)
    else:
        return JsonResponse({"error": "Invalid request method"}, status=405)

#create task
@csrf_exempt
def create_task(request):
    if request.method == "POST":
        data = json.loads(request.body)

        task= Task.objects.create(
            title=data.get("title"),
            completed=data.get("completed", False)  # use completed instead
        )
        return JsonResponse({"message": "Task created successfully"}, status=201)
    else:
        return JsonResponse({"error": "Invalid request method"}, status=405)



# Update task
@csrf_exempt
def update_task(request, id):
    if request.method == "PUT":
        data = json.loads(request.body)

        try:
            task = Task.objects.get(id=id)
        except Task.DoesNotExist:
            return JsonResponse({"error": "Task not found"}, status=404)

        task.title = data.get("title", task.title)
        task.completed = data.get("completed", task.completed)
        task.save()

        return JsonResponse({"message": "Task updated successfully"})
    else:
        return JsonResponse({"error": "Invalid request method"}, status=405)

 


# Delete task
@csrf_exempt
def delete_task(request, id):
    if request.method == "DELETE":
        try:
            task = Task.objects.get(id=id)
        except Task.DoesNotExist:
            return JsonResponse({"error": "Task not found"}, status=404)

        task.delete()
        return JsonResponse({"message": "Task deleted successfully"})
    else:
        return JsonResponse({"error": "Invalid request method"}, status=405)
