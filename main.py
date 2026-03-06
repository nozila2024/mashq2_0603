#6-misol
def son_q(son):
    if son % 3 == 0 or son % 5 == 0:
        return "Mos son"
    else:
        return "Mos emas"

res = son_q(3)
print(res)

#7-misol
def tekw(login):
    if len(login) < 5 or " " in login:
        return "Noto'g'ri login"
    else:
        return "To'g'ri login"

res = tekw("Nozila")
print(res)

#8-misol
def parol_qabuli(parol):
    if parol.isalnum():
        return "Kuchli parol"
    else:
        return "Kuchsiz parol"

res = parol_qabuli("Nozila2")
print(res)

#9-misol
def tekshir(son):
    if son > 0 and son % 2 == 0:
        return "Musbat juft"
    elif son > 0 and son % 2 != 0:
        return "Musbat toq"
    else:
        return "Manfiy yoki nol"

son = tekshir(7)
print(son)

#10-misol
def uzunlikni_solishtir(a, b):
    if len(a) == len(b):
        return "Uzunligi teng"
    else:
        return "Uzunligi teng emas"

natija = uzunlikni_solishtir("birinchi", "ikkinchi")
print(natija)
