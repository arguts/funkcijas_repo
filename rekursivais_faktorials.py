def faktoriala_rekinashana(n: int) -> int:
    """Rekursiva funkcija faktoriala rekināšanai."""
    if n <= 1:
        return 1 
    else:
        return n * faktoriala_rekinashana(n - 1)
        
skaitlis = int(input())
faktorials = faktoriala_rekinashana(skaitlis)
print(faktorials)