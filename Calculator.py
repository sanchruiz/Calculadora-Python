def calcular():
    def sumar(a,b):
        return a+b
    def multiplicacion(a,b):
        return a*b
    def resta(a,b):
        return a-b
    def division(a,b):
        if b==0:
            return "No se puede dividir por cero"
        return a/b
    print("Calculadora de Santi\n","-" * 35)
    n1=int(input("Ingresa el primer numero: "))
    n2=int(input("Ingresa el segundo numero: "))
    operacion=int(input("Que operacion deseas realizar: \n1.Suma\n2.Resta\n3.Multiplicacion\n4.Division\n"))

    if operacion==1:
        resultado=sumar(n1,n2)
        print("Resultado:",resultado)
    elif operacion==2:
        resultado=resta(n1,n2)
        print("Resultado:",resultado)
    elif operacion==3:
        resultado=multiplicacion(n1,n2)
        print("Resultado:",resultado)
    elif operacion==4:
        resultado=division(n1,n2)
        print("Resultado:",resultado)
    else:
        print("Ingresaste una opcion inconrrecta.")