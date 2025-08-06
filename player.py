#coding:utf-8

def siu_students(students, age, level):
    print("{} ({} ans) : {}".format(students, age, level))

def welcome():
    print("BIENVENUE A SEVEN INTERNATIONAL UNIVERSITY :)")

def regles():
    print("FAUT SUIVRE LE REGLEMENT INTERIEUR")
    
if __name__ == "__main__":
    print("PHASE DE TEST DE PLAYER.PY")
    siu_students("TCHAKOUNTE", "19", "ingenieur")
    welcome()
    regles()