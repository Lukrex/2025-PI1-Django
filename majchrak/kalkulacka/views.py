from django.shortcuts import render

def index(request):
    if request.method == "GET":
        vysledok = 0
    if request.method == "POST":
        try:
            a = float(request.POST['a'])
            b = float(request.POST['b'])
            op = request.POST['operator']
            if op == "+":
                vysledok =  a+b
            elif op == "-":
                vysledok = a-b
            elif op == "*":
                vysledok = a*b
            elif op == "/":
                vysledok = a/b
        except ZeroDivisionError:
            vysledok = "Nemozes delit nulou"
        except ValueError:
            vysledok = "Napis len cisla"
        except:
            vysledok = "Chyba"
    return render(request, 'kalkulacka/index.html',dict(vysledok=vysledok))
