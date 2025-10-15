from django.shortcuts import render

def index(request):
    if request.method == "GET":
        vysledok = 0
    if request.method == "POST":
        try:
            a = int(request.POST['A'])
            b = int(request.POST['B'])
            if a > b:
                vysledok = a
            elif b > a:
                vysledok = b
            else:
                vysledok = "si rovny"
        except:
            vysledok = "Chyba"
    return render(request, 'cisla_app/index.html',{"vysledok":vysledok})
