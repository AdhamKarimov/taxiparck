import re

ismtekshirish=r"^[A-Za-zʼ'‘’\-]+(?: [A-Za-zʼ'‘’\-]+)*$"
telefonraqamtek=r"^[\+]?[(]?[0-9]{3}[)]?[-\s\.]?[0-9]{3}[-\s\.]?[0-9]{4,6}$"
emailtekshirish=r"[^@ \t\r\n]+@[^@ \t\r\n]+\.[^@ \t\r\n]+"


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


class Car:
    def __init__(self,raqami,seria, name,km, year,rangi, kunliknarxi):
        self.raqami=raqami
        self.seria=seria
        self.name = name
        self.km=km
        self.year = year
        self.rangi=rangi
        self.kunliknarxi = kunliknarxi
        self.ijarada = False
        self.user=None

class User:
    def __init__(self, ismi, familyasi, seria,phone,email,pasword):
        self.ismi = ismi
        self.familyasi = familyasi
        self.seria = seria
        self.phone=phone
        self.email=email
        self.pasword=pasword
        self.ijaradagimashinalar = []
        self.is_active=False
        self.is_admin=False

class Order:
    def __init__(self,user,car,data_start,data_end,kun,jami):
        self.user=user
        self.car=car
        self.data_start=data_start
        self.data_end=data_end
        self.kun=kun
        self.jami=jami
        self.active=False

class Taxiparck:
    def __init__(self):
        self.balance = 0
        self.cars = []
        self.ijaradagimashinalar = []
        self.user=[]
        self.orders=[]

    def add_car(self):
        raqami=input("moshina raqami:")
        seria_id=input("seria idsini kiriting:")
        name=input("moshina nomi:")
        km=float(input("yurgan km:"))
        year=int(input("moshina ishlab chiqarilgan yili:"))
        rangi=input("rangi:")
        kunliknarxi=float(input("kunlik narxi:"))
        c1=Car(raqami,seria_id,name,km,year,rangi, kunliknarxi)
        self.cars.append(c1)

    def add_user(self):
        ismi=self.ismtek()
        familyasi=input("familya kiriting:")
        seria=input("seria kiriting")
        phone=self.telefontek()
        email=self.emailtek()
        pasword=int(input("password"))
        t1=User(ismi,familyasi,seria,phone,email,pasword)
        self.user.append(t1)

    def ismtek(self):
        while True:
            name = input("ismi kiriting:")
            if re.fullmatch(ismtekshirish, name):
                return name
            else:
                print("ism xato qayta kiriting")

    def telefontek(self):
        while True:
            phone = input("telefon raqami kiriting:")
            if re.match(telefonraqamtek, phone):
                return phone
            else:
                print("telefon raqam xato qayta kiriting")

    def emailtek(self):
        while True:
            email = input("email kiriting:")
            if re.match(emailtekshirish, email):
                return email
            else:
                print("emai xato qayta kiriting")


    def view_cars(self):
        for item in self.cars:
            print(f"raqami:{item.raqami} seria:{item.seria} name:{item.name} km:{item.km} year:{item.year} rangi:{item.rangi} ijara narxi kunlik:{item.kunliknarxi}so'm")


    def view_user(self):
        for item in self.user:
            print(f"ismi:{item.ismi} familyasi:{item.familyasi} seria:{item.seria} phone:{item.phone} email:{item.email}")


    def tahrirlash(self):
        if not self.cars:
            print("hozircha hech qanday mahina yo'q")
            return
        while True:
            try:
                raqami = input("tahrirlash uchun mashina raqamini kiriting")
                for item in self.cars:
                    if item.raqami == raqami:
                        break
                else:
                    print("bunday mashina tipilmadi")
                    return
                while True:
                    print("nimani tahrirlamoqchisiz")
                    print("1.mashina raqamini")
                    print("2.seria")
                    print("3.name")
                    print("4.km")
                    print("5.year")
                    print("6.rangi")
                    print("7.kunlik ijara narxi")
                    print("8.chiqish")
                    tanlov = input("tanlovni kiriting")
                    if tanlov == "1":
                        yangi_raqam = input(f"yangi raqam kiriting:{item.raqami}")
                        item.raqami=yangi_raqam
                    elif tanlov == "2":
                        yangi_seria = input(f"yangi seria raqam kiriting:{item.seria}")
                        item.seria=yangi_seria
                    elif tanlov=="3":
                        yangi_name=input(f"yangi name:{item.name} ")
                        item.name=yangi_name
                    elif tanlov=="4":
                        yangi_km=input(f"yangi km:{item.km} ")
                        item.km=yangi_km
                    elif tanlov=="5":
                        yangi_year=int(input(f"yagi year:{item.year}"))
                        item.year=yangi_year
                    elif tanlov=="6":
                        yangi_rang=input(f"yangi rang:{item.rangi}")
                        item.rangi=yangi_rang
                    elif tanlov=="7":
                        yangi_narx=float(input(f"yangi ijara narxi:{item.kunliknarxi}"))
                        item.kunliknarxi=yangi_narx
                    elif tanlov=="8":
                        print("tahrirlashdan chiqildi")
                        return
            except:
                print("xato")
                break
    def user_edit(self):
        if not self.user:
            print("hozircha hech qanday user yo'q")
            return
        while True:
            try:
                raqami = input("tahrirlash uchun user phone raqamini kiriting")
                for item in self.user:
                    if item.phone == raqami:
                        break
                else:
                    print("bunday user topilmadi")
                    return
                while True:
                    print("nimani tahrirlamoqchisiz")
                    print("1.ismi")
                    print("2.familyasi")
                    print("3.seria")
                    print("4.phone")
                    print("5.email")
                    print("6.chiqish")
                    tanlov = input("tanlovni kiriting")
                    if tanlov == "1":
                        yangi_ism=input(f"yangi ism kiriting:{item.ismi}")
                        if yangi_ism.strip():
                            if re.match(ismtekshirish, yangi_ism):
                                item.ismi = yangi_ism
                            else:
                                print("ism xato eski ism saqlandi")
                    elif tanlov=="2":
                        yangi_familya=input(f"yangi familya:{item.familyasi} ")
                        item.familyasi=yangi_familya
                    elif tanlov == "3":
                        yangi_seria = input(f"yangi seria raqam kiriting:{item.seria}")
                        item.seria=yangi_seria
                    elif tanlov=="4":
                        yangi_phone= input(f"yangi telefon raqam kiriting{item.phone}")
                        if yangi_phone.strip():
                            if re.match(telefonraqamtek, yangi_phone):
                                item.phone = yangi_phone
                    elif tanlov=="5":
                        yangi_email=input(f"yagi email:{item.email}")
                        if yangi_email.strip():
                            if re.match(emailtekshirish,yangi_email):
                                item.email=yangi_email
                    elif tanlov=="6":
                        print("tahrirlashdan chiqildi")
                        return
            except:
                print("xato")
                break
    def view_berilmagan(self):
        for item in self.cars:
            if item.ijarada==False:
                print(f"raqami:{item.raqami} name:{item.name} year:{item.year} rangi:{item.rangi} ijara narxi kunlik:{item.kunliknarxi}so'm")
    def view_berilgan(self):
        for item in self.cars:
            if item.ijarada==True:
                print(f"raqami:{item.raqami} name:{item.name} year:{item.year} rangi:{item.rangi} ijara narxi kunlik:{item.kunliknarxi}so'm")
    def ijaraga_berish(self):
        self.view_berilmagan()
        raqami=input("ijaraga olmoqchi bo'lgan mashina raqamini kiriting")
        for item in self.cars:
            if item.ijarada==False and raqami==item.raqami:
                ismi=self.ismtek()
                familya=input("familyangizni kiriting:")
                seria=int(input("seria"))
                phone=self.telefontek()
                email=self.emailtek()
                for i in self.orders:
                    if i.user.phone == phone and i.active==True:
                        print("sizga mashina berilmaydi")
                        return
                user = User(ismi, familya, seria, phone, email)
                self.user.append(user)

                print("boshlnish sanasi")
                k=int(input("kun:"))
                oy=int(input("oy:"))
                y=int(input("yil:"))

                print("tugash sanasi")
                k2=int(input("kun:"))
                oy2=int(input("oy"))
                y2=int(input("yil"))

                kun=sana(k,oy,y,k2,oy2,y2)
                jami=kun*item.kunliknarxi

                order=Order(user,item,(k,oy,y),(k2,oy2,y2),kun,jami)
                order.active=True
                self.orders.append(order)
                item.ijarada=True
                user.ijaradagimashinalar.append(item)
                user.is_active=True
                self.balance+=jami
                print(f"maashini ijaraga berildi:{kun}kun | to'lov:{jami}so'm")
                return
            print("mashina tipilmadi yoki band")


    def band_qilish(self):
        self.view_berilmagan()
        raqami = input("band qilmoqchi bo'lgan mashina raqamini kiriting")
        for item in self.cars:
            if item.ijarada == False and raqami == item.raqami:
                ismi = self.ismtek()
                familya = input("familyangizni kiriting:")
                seria = int(input("seria"))
                phone = self.telefontek()
                email = self.emailtek()
                for i in self.orders:
                    if i.user.phone == phone and i.active == True:
                        print("sizga mashina berilmaydi")
                        return
                user = User(ismi, familya, seria, phone, email)
                user.is_active=False
                item.ijarada=True
                item.band_user=user
                self.user.append(user)
                order=Order(user,item,None,None,0,0)
                order.active=False
                self.orders.append(order)

                print(f"mashini {item.raqami} band qilindi")
                return
        print("mashina topilmadi yoki band")

    def ban_ijaraolish(self):
        phone=input("band qilgan shartnomadagi phone raqamingizni kiriting")
        b=False
        for order in self.orders:
            if order.user.phone==phone and order.active==False:
                b=True
                print("boshlnish sanasi")
                k = int(input("kun:"))
                oy = int(input("oy:"))
                y = int(input("yil:"))

                print("tugash sanasi")
                k2 = int(input("kun:"))
                oy2 = int(input("oy"))
                y2 = int(input("yil"))
                kun = sana(k, oy, y, k2, oy2, y2)
                jami = kun * order.car.kunliknarxi
                order.active=True
                order.data_start=(k,oy,y)
                order.data_end=(k2,oy2,y2)
                order.kun=kun
                order.jami=jami
                order.user.is_active=True
                self.balance+=jami
                print(f"{order.car.name}uchun shartnoma faol bo'ldi {kun}kun tolov:{jami}so'm")
                return
        if not b:
            print("bu telefon raqam bo'yicha band qilingan  shartnoma yo'q")

    def ijara_qabu(self):
        mraqm=input("topshirmoqchi bo'lgan mashina raqamini kiriting")
        for order in self.orders:
                if order.car.raqami==mraqm and order.active:
                    order.active=False
                    order.car.ijarada=False
                    order.user.is_active=False
                    print(f"{order.car.name} muvofaqiyatli qaytarildi")
                    return
        print("bunday mashina ijarada emas")

    def view_balans(self):
        print(f"kompanyaning hozirgi balansi:{self.balance}so'm")

    def login(self):
        name=input("username:")
        pasword=int(input("password:"))
        for item in self.user:
            if item.ismi==name and item.pasword==pasword:
                return item,True
            return 1,False




def admin(p:Taxiparck):
    while True:
        kod = input("1.add car\n2.add user\n3.view car\n4.view user\n5.edit car\n6.edit user\n7.ijaraga berish\n8.ijarani qabul qilish\n9.view berilmagan\n10.view berilgan\n11.band qilish\n12.view balans\n13.band qilingan mashinani olish\n14.break\n->")
        if kod=="1":
            p.add_car()
        elif kod=="2":
            p.add_user()
        elif kod=="3":
            p.view_cars()
        elif kod=="4":
            p.view_user()
        elif kod=="5":
            p.tahrirlash()
        elif kod=="6":
            p.user_edit()
        elif kod=="7":
            p.ijaraga_berish()
        elif kod=="8":
            p.ijara_qabu()
        elif kod=="9":
            p.view_berilmagan()
        elif kod=="10":
            p.view_berilgan()
        elif kod=="11":
            p.band_qilish()
        elif kod=="12":
            p.view_balans()
        elif kod=="13":
            p.ban_ijaraolish()
        elif kod=="14":
            parc(p)
        else:
            print("ko'rsatilganlaridan birini kiriting")

def taxi():
    while True:
        kod=input("1.tahrirlash\n2.bo'sh mashinalar\n3.chiqish\n->")
        if kod=="1":
            p.user_edit()
        elif kod=="2":
            p.view_berilmagan()
        elif kod=="3":
            parc(p)
        else:
            print("ko'rsatilganlaridan birini tanlang")



p=Taxiparck()
amin=User("admin","admin",1,'+998330610006','admin@gmail.com',0000)
admin.is_admin=True
p.user.append(amin)

def parc(p:Taxiparck):
    while True:
        user=p.login()
        if user[1]:
            print("xush kelibsiz admin")
            admin(p)
        elif user[0]:
            print("xush kelibsiz user")
            taxi()
        else:
            print("user yoki password xato")

parc(p)
