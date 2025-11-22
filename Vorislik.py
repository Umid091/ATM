
class Card:
    def __init__(self,owner, seria, balans, password):
        self.owner=owner
        self.seria=seria
        self.phone=""
        self.balans=balans
        self.password=password

class ATM:
    def __init__(self,bank):
        self.bank=bank
        self.cards=[]


    def add_card(self):
        owner=input("ismni kirirting")
        seria=input("seriani kiriting")
        balans=int(input("balansni kiriting"))
        password=int(input(" parolni kiriting"))
        card1=Card(owner,seria,balans,password,)
        self.cards.append(card1)


    def delete_card(self):
        seria=input("seriyani kirting")
        for i in self.cards:
            if i.seria==seria:
                self.cards.remove(i)
                print("karta muvovaqiyatli   o'chirildi")
                sys.exit()

        print("bunday karta topilmadi")


    def add_balans(self):
        password=input("passwordni kirting")

        for i in self.cards:
            if i.password==password:
                seria=int(input("seriani kiriting"))
                if i.seria==seria:

                    sum=int(input("qo'shiladigan summani kiriting"))

                    yangi_balans=i.balans+sum
                    i.balans=yangi_balans
                    self.cards.append(i)
                    print("kartaga balans qo'shilsi")

        print("bunday karta mavjud emas ")

    def get_mony(self):
        password = input("passwordni kirting")

        for i in self.cards:
            if i.password == password:
                seria = int(input("seriani kiriting"))
                if i.seria == seria:
                    sum=int(input("Yechiladigan summani kiriting"))
                    if i.balans>sum:
                        yangi_balans=i.balans-sum
                        i.balans=yangi_balans
                        self.cards.append(i)
                        print(f"kardan pul muvofaqiyatli yechildi yangi balan {i.balans}")
                    else:
                        print("balnsda pul yettarli emas")

                else:
                    print("bunday karta mavjut emas")
            print("parol xato")

    def sms(self):
        password = input("passwordni kirting")

        for i in self.cards:
            if i.password == password:
                seria = int(input("seriani kiriting"))
                if i.seria == seria:
                    if i.phone=="":
                        phone = input("phone ni kirting")
                        i.phone=phone
                        self.cards.append(i)
                    else:
                        print("bunga sms xabarnoma allaqachon ulangan")
                else:
                    print('bunday card mavjud emas')
            else:
                print("parol xato")

    def card_balans(self):
        password = input("passwordni kirting")

        for i in self.cards:
            if i.password == password:
                seria = int(input("seriani kiriting"))
                if i.seria == seria:
                    print(f"karta balnsd  >>{i.balans}")
                else:
                    print("bunday karta mavjud emas ")
            else:
                print("parol xato")



    def view_cards(self):
        for i in self.cards:
            print(f"owner:{i.owner}, seria:{i.seria}, balans:{i.balans}, password:{i.password}")

    def manager(self):
        while True:
            print("1.add_card \n 2.delete_card \n 3.add_balans \n 4.get_mony \n 5.sms \n 6.card_balans \n 7.view_cards")
            kod = input("tanlov(1/2/3/4/5/6/7)")
            if kod == "1":
                atm.add_card()
            elif kod == "2":
                atm.delete_card()
            elif kod == "3":
                atm.add_balans()
            elif kod == "4":
                atm.get_mony()
            elif kod == "5":
                atm.sms()
            elif kod == "6":
                atm.card_balans()
            elif kod == "7":
                atm.view_cards()
            else:
                break

atm=ATM("NBU")
atm.manager()
































atm=ATM("NBU")
atm.add_card()

