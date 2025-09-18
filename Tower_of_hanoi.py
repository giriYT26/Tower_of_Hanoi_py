def TowerOfhanoi(n,source,destination,auxiliary):
    if n == 1:
        print(f"Move disk 1 from source {source} to destination {destination}")
        return
    TowerOfhanoi(n-1,source,auxiliary,destination)
    print(f"Move disk {n} from source {source} to destination {destination}")
    TowerOfhanoi(n-1,auxiliary,destination,source)

#The Recursion shoud happen only for 2**n - 1 times
n = 3
TowerOfhanoi(n,"A","B","C")