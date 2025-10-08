from django.shortcuts import render

def index(request):
    if request.method == "GET":
        vysledok = 0
    if request.method == "POST":
        a = int(request.POST['a'])
        b = int(request.POST['b'])
        op = request.POST['operator']
        if op == "+":
            vysledok =  a+b
        elif op == "-":
            vysledok = a-b
        elif op == "*":
            vysledok = a*b
        elif op == "/":
            vysledok = a/b
    return render(request, 'kalkulacka/index.html',dict(vysledok=vysledok))
