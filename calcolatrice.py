
def add(num1, num2):
    return num1 + num2
def subtract(num1, num2):                               
    return num1 - num2                                  
def multiply(num1, num2):
    return num1 * num2
def divide(num1, num2):
    return num1 / num2

operations = {                                          
    "+": add,                                           
    "-": subtract,
    "*": multiply,                                      
    "/": divide                                         
}

def calculator():
    num1 = float(input("Inserire il primo numero: "))
                                                    
                                                        
    for symbol in operations: #Ciclo For Each, cicla finquando ci sono degli elementi all'interno del dizionario operations
        print(symbol) 

    flag = True

    while flag:
        operation_symbol = input("Scegli la tua operazione: ") #Input dell'operando
        num2 = float(input("Inserire il prossimo numero: "))
                                                       
        calculation_function = operations[operation_symbol] #Assegna alla variabile il simbolo dell'operazione, prendendolo dal dizionario operations
        result = calculation_function(num1, num2) #Tramite il dizionario, associa il nome della funzione al simbolo, che trasforma in funzione aggiungendo le parentesi e i paramentri      
        print(f"{num1} {operation_symbol} {num2} = {result}")

        if input(f"Scrivi 'y' per continuare a calcolare {result}, oppure premi 'n' per iniziare un nuovo calcolo: ") == "y":
            num1 = result
        else:
            flag = False
            calculator()
calculator()