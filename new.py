

def kabisa(y):
    if y %400 ==0 :
        return True
    if y%100 !=0 and y%4 == 0:
        return True
    else:
        return False

def yil_kun(y):
    return 366 if kabisa(y) else 365

def kun_sana(k1, oy1, y1):
    kunlar = [31, 28,  31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
    if kabisa(y1):
        kunlar[1] = 29

    sum_kun = k1
    for i in range(oy1-1):
        sum_kun +=kunlar[i]
    return sum_kun

def sana(k, oy, y, k2, oy2, y2):
    if y == y2:
        kun_sum = kun_sana(k2, oy2, y2) - kun_sana(k, oy, y)
        return kun_sum


    kun1 = yil_kun(y) - kun_sana(k, oy, y)

    orasi = 0

    for y in range(y+1, y2):
        orasi +=yil_kun(y)

    kun2 = kun_sana(k2,oy2,y2)

    return kun1 + orasi + kun2

print(sana(3,3, 2027, 3, 3, 2028))



