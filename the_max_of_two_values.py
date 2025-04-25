def return_maximum_of_two_nums(num_x: int, num_y: int) -> int:
    """
    Funkcija no diviem skaitliem noskaidro, kurš ir lielākais.
    Parametri:
    num_x : int ir pirmais skaitlis, num_y : int ir otrais skaitlis.
    
    Funkcijas rezultāts: 
    int - lielākais no diviem skaitļiem, ja vienādi tad pirmais skaitlis
    """
    if num_x >= num_y:
        return num_x
    else:
        return num_y
    
max_num = return_maximum_of_two_nums(2, 3)
print(max_num)
print( return_maximum_of_two_nums(12, 50))
