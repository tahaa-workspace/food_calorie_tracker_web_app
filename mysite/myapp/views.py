# from django.shortcuts import render
# from .models import Food, Consume
# # Create your views here.
# def index(request):
    
#     if request.method == "POST":
#         food_consumed = request.POST['food_consumed']
#         consume = Food.objects.get(name=food_consumed)
#         user = request.user
#         consume = Consume(user=user, food_consumed = consume)
#         consume.save()
#         foods = Food.objects.all()
        
#     else:
#         foods = Food.objects.all()
#     consumed_food = Consume.objects.filter(user=request.user)

#     return render(request, 'myapp/index.html', {'foods':foods, 'consumed_food': consumed_food})

from django.shortcuts import render
from .models import Food, Consume

def index(request):
    if request.method == "POST":
        food_consumed = request.POST['food_consumed']
        food_obj = Food.objects.get(name=food_consumed)

        if request.user.is_authenticated:
            consume = Consume(user=request.user, food_consumed=food_obj)
        else:
            consume = Consume(food_consumed=food_obj)  # ✅ no user attached
        consume.save()

    foods = Food.objects.all()

    if request.user.is_authenticated:
        consumed_food = Consume.objects.filter(user=request.user)
    else:
        consumed_food = Consume.objects.filter(user__isnull=True)  # ✅ show only guest entries

    return render(request, 'myapp/index.html', {'foods': foods, 'consumed_food': consumed_food})
