from django.shortcuts import render


def desplegarTemplate(request):
    data = {"nombre" : "Paul"}
    return render(request, 'tenplateapp/ejemplo1.html', data)

def desplegarTemplate2(request):
    data1 = {"ID": "123", "nombre" : "Axel", "Email" : "Axel.duran@inacapmail.cl"}
    return render(request, 'tenplateapp/userinfotemplate.html', data1)

def desplegarDiccionario(request):
    estructura = {}
    mono = True
    numero = 1
    for i in range(1,11):
        lista =[]
        for j in range(i):
            lista.append(mono)
            mono = not mono
        estructura ['Elemento ' +str(numero)] = lista
        numero /=10
    
    return render(request, 'tenplateapp/ejemplo3.html',{'datos' : estructura})

