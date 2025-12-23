print("ШНХos 'BIOS' start")
def bioserr(errcode):
    space=" "*30
    errform=f"""
    ШНХos ERROR  BIOS                                              {space}|
                                                                   {space}|
    @   /                                                          {space}|
       |                                                           {space}|
    @   \\                                                          {space}|
                                                                   {space}|
    Во время запуска программы была обнаружена критическая ошибка  {space}|
                                                                   {space}|
    Код ошибки : {errcode}                                         |
                                                                   {space}|
    Попробуйте прочитать readme для доп. информации                {space}|"""
    return errform

print("Попытка установки модулей : ", end="")
try:
    import keyboard
    import time
    import os
    from datetime import datetime
except ModuleNotFoundError as e:
    ERROR=bioserr("S02 (NotInstalledRequriedModules)    ")
    print("\033[37m\033[44m{}\033[0m".format(ERROR))
    

print("Успешно")

def safemode():
    print("Безопасный режим")
    time.sleep(2)
    os.system("cls")
    print("=========Безопасный режим=========\nВыберите неободимое действие:\n1.Сброс файла 'profiles'")
    action=int(input("Ваше действие : "))
    while True:
        if action==1:
            print("Внимание дальнейшее действие сбросит все ваши профили и пароли к стандартным значениям, вы уверены что хотите продолжить?")
            action=input("[y-да/n-нет] : ")
            if action=="n": safemode()
            if action=="y": break
    with open("profiles.txt", "w") as file:
        print("Сброс файла")
        file.write(f"1username=admin      (administrator)\n1password=admin\n2username=admin\n2password=admin\n3username=admin\n3password=admin\nultpassword=qwerty123456\nfirststeps=True\nstartupcfg=False")
        print("Успешно, все данные сброшены")
    time.sleep(2)
    safemode()


        
count=0
while True:
    if keyboard.is_pressed('m+s'):
        safemode()
        break
    if count==400: break
    count=count+1
    time.sleep(0.002)

print("Попытка перехода в папку 'bin' : ", end="")
crprof=False
err=False
try:
    direct=os.path.abspath(__file__)
    direct=direct[0:len(direct)-7]
    main_direct=direct
    direct=direct+"bin"
    try:
        os.chdir(direct)
        print("успешно")
        try:
            print("Чтение файла профилей : ",end="")
            with open('profiles.txt', 'r') as file:
                content = file.read()
                data=content.split("\n")
                print("Успешно")
        except FileNotFoundError:
            ERROR=bioserr("S01 (NoProfileFileERROR)(autofix)      ")
            os.system("cls")
            print("\033[37m\033[44m{}\033[0m".format(ERROR))
            time.sleep(10)
            os.system("cls")
            print("AUTOFIX protocol start")
            time.sleep(1)
            with open("profiles.txt", "w") as file:
                ultpassword=False
                firststeps=True
                file.write(f"1username=admin      (administrator)\n1password=admin\n2username=admin\n2password=admin\n3username=admin\n3password=admin\nultpassword={ultpassword}\nfirststeps={firststeps}\nstartupcfg=False")
            print("Файл профилей успешно создан")
            err=True
            print("Успешно создан основной профиль с правамии администрации\nПрофиль доступен как:\nLogin:admin password:admin")
            print("Нажмите 'Enter' для продолжения")
            temp=input()
            os.startfile(os.path.abspath(__file__)) 
            exit()
    except FileNotFoundError:
        os.system("cls")
        ERROR=bioserr("S06 (Nodirect'bin')                    ")
        print("\033[37m\033[44m{}\033[0m".format(ERROR))
        time.sleep(10)
        os.system("cls")
except Excpetion as err:
    print(err)
    exit()

try:
    print("Чтение файла сохранения настроек для профиля 'a' : ", end="")
    with open('settingsa.txt', 'r') as file:
        content = file.read()
        setta=content.split("\n")
        print("Успешно")
except FileNotFoundError:
    ERROR=bioserr("S01 (NoSettingsFileError)(autofix)     ")
    os.system("cls")
    print("\033[37m\033[44m{}\033[0m".format(ERROR))
    time.sleep(10)
    os.system("cls")
    print("AUTOFIX protocol start")
    time.sleep(1)
    with open("settingsa.txt", "w") as file:
        ultpassword=False
        firststeps=True
        file.write(f"startupcfg=False")
    err=True
    print("Успешно создан файл настроек для профиля 'a'")

try:
    print("Чтение файла сохранения настроек для профиля 'b' : ", end="")
    with open('settingsb.txt', 'r') as file:
        content = file.read()
        settb=content.split("\n")
        print("Успешно")
except FileNotFoundError:
    ERROR=bioserr("S01 (NoSettingsFileError)(autofix)     ")
    os.system("cls")
    print("\033[37m\033[44m{}\033[0m".format(ERROR))
    time.sleep(10)
    os.system("cls")
    print("AUTOFIX protocol start")
    time.sleep(1)
    with open("settingsb.txt", "w") as file:
        ultpassword=False
        firststeps=True
        file.write(f"startupcfg=False")
    err=True
    print("Успешно создан файл настроек для профиля 'b'")

try:
    print("Чтение файла сохранения настроек для профиля 'c' : ", end="")
    with open('settingsc.txt', 'r') as file:
        content = file.read()
        settc=content.split("\n")
        print("Успешно")
except FileNotFoundError:
    ERROR=bioserr("S01 (NoSettingsFileError)(autofix)     ")
    os.system("cls")
    print("\033[37m\033[44m{}\033[0m".format(ERROR))
    time.sleep(10)
    os.system("cls")
    print("AUTOFIX protocol start")
    time.sleep(1)
    with open("settingsc.txt", "w") as file:
        ultpassword=False
        firststeps=True
        file.write(f"startupcfg=False")
    err=True
    print("Успешно создан файл настроек для профиля 'c'")

if err==True:
    os.startfile(os.path.abspath(__file__)) 
    exit()
    
if err==False:
    print("Запись полученных данных в переменные : ",end="")
    temp=data[0]
    ausername=temp[10:len(temp)]
    temp=data[1]
    apassword=temp[10:len(temp)]
    temp=data[2]
    busername=temp[10:len(temp)]
    temp=data[3]
    bpassword=temp[10:len(temp)]
    temp=data[4]
    cusername=temp[10:len(temp)]
    temp=data[5]
    cpassword=temp[10:len(temp)]
    temp=data[6]
    ultpassword=temp[12:len(temp)]
    print("Успешно")

print("ШНХos BIOS end")

time.sleep(1)

os.system("cls")

time.sleep(1.5)
logo="""
 __   __   __   __     __  ___    ___
|  | |  | |  | |  |   |  | \\  \\  /  /
|  | |  | |  | |  |___|  |  \\  \\/  /
|  | |  | |  | |   ___   |   \\    /
|  | |  | |  | |  |   |  |   /    \\
|  |_|  |_|  | |  |   |  |  /  /\\  \\
|____________| |__|   |__| /__/  \\__\\
 Швейцарский    Нож        Хакера
 beta v3.1 by dimentodd
"""
print(logo)
time.sleep(3)

def firststepspr():
    print("1. создания профиля с провами администрации :")
    ausername=input("Введите имя вашего пользователя (англ. ): ")
    apassword=input("Введите пароль для вашего пользователя (англ. ): ")
    print("2. Создание универсального ключа (Может быть использован в ситуациях как дальнейшее изменение пароля и т.д.):")
    ultpassword=input("Введите универсальный ключ : ")
    firststeps=False
    with open("profiles.txt", "w") as file:
        file.write(f"1username={ausername}      (administrator)\n1password={apassword}\n2username={busername}\n2password={bpassword}\n3username={cusername}\n3password={cpassword}\nultpassword={ultpassword}\nfirststeps={firststeps}\nstartupcfg={startupcfg}")
    print("Данные успешно перезаписаны\nПервоначальная настройка окончена, спасибо за использование ШНХos\nПрограмма автоматически перезагрузится и вы сможете зайти в своего пользователя")
    time.sleep(8)
    os.startfile(os.path.abspath(__file__))
    exit()



def profiles():
    act=0
    while True:
        os.system("cls")
        profileslist=[ausername, busername, cusername]
        aprofile=ausername
        bprofile=busername
        cprofile=cusername
        temp=0
        profileslist[act]=">"+profileslist[act]
        print("Выберите профиль :")
        print(profileslist[0])
        print(profileslist[1])
        print(profileslist[2])
        time.sleep(0.2)
        while True:
            if keyboard.is_pressed('up'):
                if act!=0:act=act-1
                break
            if keyboard.is_pressed('down'):
                if act<len(profileslist)-1:act=act+1
                break
            if keyboard.is_pressed('enter'):
                if act==0 :
                    profile="a"
                    usettings=setta
                if act==1 :
                    profile="b"
                    usettings=settb
                if act==2 :
                    profile="c"
                    usettings=settc
                profileenter(profile, usettings)
                break
        profileslist[0], profileslist[1], profileslist[2] = aprofile, bprofile, cprofile

def profileenter(profile, usettings):
    a=input()
    isadmin=False
    user=profile
    if profile=="a":
        isadmin=True
        username=ausername
        password=apassword
    if profile=="b":
        username=busername
        password=bpassword
    if profile=="c":
        username=cusername
        password=cpassword
    while True:
        time.sleep(0.1)
        os.system("cls")
        print(f"Вход в аккаунт {username}")
        chose=input("Введите пароль ('back' чтобы вернуться): ")
        if chose=="back":
            profiles()
            break
        if chose==password:
            userdata=[username, isadmin, usettings, user]
            os.system("cls")
            startupcfg(userdata)
        else:
            print("Неверный пароль!")
            time.sleep(2)

temp=data[7]
firststeps=temp[11:len(temp)]
if firststeps=="True": firststeps=True
if firststeps==True:
    print("Вас приветствует ознокамительная программа ШНХos 'FirstSteps' Хотите ли вы пройти меня?\n1.Да 2.нет")
    while True:
        if keyboard.is_pressed('1'):
            firststepspr()
            break
        if keyboard.is_pressed('2'):
            with open("profiles.txt", "w") as file:
                file.write(f"1username={ausername}\n1password={apassword}\n2username={busername}\n2password={bpassword}\n3username={cusername}\n3password={cpassword}\nultpassword={ultpassword}\nfirststeps=False\nstartupcfg={startupcfg}")
            profiles()
            break

def menu(userdata):
    act=0
    while True:
        os.system("cls")
        print("==========Меню==========")
        actions=["Чат", "Терминал\n\n\n", "Настройки", "Выход"]
        act1=actions[0]
        act2=actions[1]
        act3=actions[2]
        act4=actions[3]
        actions[act]=">"+actions[act]
        print(actions[0],actions[1],actions[2],actions[3], sep="\n")
        time.sleep(0.2)
        while True:
            if keyboard.is_pressed('up'):
                if act!=0:act=act-1
                break
            if keyboard.is_pressed('down'):
                if act<len(actions)-1:act=act+1
                break
            if keyboard.is_pressed('enter'):
                if act==0 : print("action 1")
                if act==1 : terminal(userdata)
                if act==2 : settings(userdata)
                if act==3 : exit()
                time.sleep(1)
                break

def settings(userdata):
    act=0
    username=userdata[0]
    print()
    while True:
        os.system("cls")
        print("==========Настройки==========")
        actions=["1.Смена имени пользователя и пароля", "заварить чай", "Назад"]
        act1=actions[0]
        act2=actions[1]
        act3=actions[2]
        actions[act]=">"+actions[act]
        print(actions[0],actions[1],actions[2], sep="\n")
        time.sleep(0.2)
        while True:
            if keyboard.is_pressed('up'):
                if act!=0:act=act-1
                break
            if keyboard.is_pressed('down'):
                if act<len(actions)-1:act=act+1
                break
            if keyboard.is_pressed('enter'):
                if act==0 : print("action 1")
                if act==1 :
                    while True:
                        print("Как заврить чай:\n1.Произведите нагрев необходимго объема вещевства H2O при учете расширения расстояния между молекулами вещевства для исбежания переисбытка вещевства\n2. Своим манипуляторным устройством возьмите пакет с травой наименовоной как чай (Не перепутайте со снюсом)\n3. После успешного нагрева вещевства H20 также известного как ВОДА до температуры кипения, которая является 100 градусами по цельсию перелейте уже разогретое вещевство в необходимый вам сосуд(/-т) или же столовый прибор\n4. Переместите выше указанный физический объект известный как пакетик чая (или снюса) в уже подготовленный сосуд или же столовый прибор (для подробности ещё раз прочтите пункт 3)\n5.После того как вы опустили объект в вам удобный сосуд или столовый прибор должна начатся химическая реакция соединения с вещевством H20 (или слюной), в ходе которой один из признаков протикания реакции будет евлятся изменения цвета жидкости и преобретения запаха\n6.Во избежания травм также известных как ожог вам советуется подождать пока ваше новое вещевство не преобретёт приемлемую для вас температуру")
                        temp=input("Введите 'back' для выхода :")
                        if temp=="back": break
                        os.system("cls")
                if act==2 : menu(userdata)
                time.sleep(1)
                break
    
def startupcfg(userdata):
    print("0")
    temp=userdata[2]
    tempa=temp[0]
    startupcfg=tempa[11:len(tempa)]
    print(startupcfg)
    startupcfg=str(startupcfg)
    if startupcfg=="True":
        print("Запуск startupcfg")
        print("Переход в директорию advanced")
        direct=os.path.abspath(__file__)
        direct=direct[0:len(direct)-7]
        direct=direct+"advanced/startupcfg"
        temp=userdata[3]
        profile=temp
        if profile=="a": filename="startup_cfga"
        if profile=="b": filename="startup_cfgb"
        if profile=="c": filename="startup_cfgc"
        print("1")
        try:
            os.chdir(direct)
            print(f"Успешно\nТекущая рабочая директория: {direct}")
            print("Попытка чтения файла startup_cfg.txt")
            print("2")
            try:
                with open(f'{filename}.txt', 'r') as file:
                    print("3")
                    data = file.read()
                    print("Успешно")
                    try:
                        print("Попытка запуска файла 'startup_cfg.txt'")
                        exec(data)
                    except Exception as error:
                        os.system("cls")
                        ERROR=bioserr("S05 (CorruptedStartupcfgFile)          ")
                        print("\033[37m\033[44m{}\033[0m".format(ERROR))
                        time.sleep(10)
                        os.system("cls")
                        print(error)
                        time.sleep(5)
                        os.system("cls")
                        print("Выход")
                        time.sleep(3)
                        exit()
            except FileNotFoundError:
                os.system("cls")
                ERROR=bioserr("S04 (NoStartupcfgFile)(Notcritical)    ")
                print("\033[37m\033[44m{}\033[0m".format(ERROR))
                time.sleep(10)
                os.system("cls")
        except FileNotFoundError:
            os.system("cls")
            ERROR=bioserr("S03 (Nodirect'advanced')(Not critical) ")
            print("\033[37m\033[44m{}\033[0m".format(ERROR))
            time.sleep(10)
            os.system("cls")
    menu(userdata)

def keycheck(key):
    import time
    from datetime import datetime
    iskeytrue=True
    key=str(key)
    print(key)
    x1=key[0:2]
    x2=key[2:4]
    x3=key[4:6]
    x4=key[6:8]
    x5=key[8:10]
    x6=key[10:12]
    x7=key[12:14]
    x8=key[14:16]
    x9=key[16:18]
    x10=key[18:20]
    x11=key[20:22]
    x12=key[22:24]
    print(x1, x2, x3, x4, x5, x6, x7, x8, x9, x10, x11, x12)
    temp=int(x1)%2
    if temp!=0: iskeytrue=False
    if iskeytrue==False : print(1, "killniggers")
    t = time.localtime()
    time = time.strftime("%H:%M:%S", t)
    temp=time[0:2]
    if x2!=temp: iskeytrue=False
    if iskeytrue==False : print(2, "killniggers")
    temp=time[3:5]
    temp=int(temp)
    print(x3, type(x3))
    print(temp, type(temp))
    if int(x3)!=temp: iskeytrue=False
    if iskeytrue==False : print(3, "killniggers")
    now = datetime.now()
    day = now.weekday()
    temp=day
    print(temp, type(temp), x4, type(x4))
    if int(x4)!=temp: iskeytrue=False
    if iskeytrue==False : print(4, "killniggers")
    year = now.year
    year=str(year)
    temp=year[2:4]
    if int(x5)!=temp: iskeytrue=False
    if iskeytrue==False : print(5, "killniggers")
    month = now.month
    temp=month
    print(temp)
    if x8!=temp: iskeytrue=False
    if iskeytrue==False : print(6, "killniggers")
    month_day = now.day
    temp=month_day
    if x9!=temp: iskeytrue=False
    if iskeytrue==False : print(7, "killniggers")
    if int(x10)*9>99: iskeytrue=False
    if iskeytrue==False : print(8, "killniggers")
    temp=abs(int(x6)-int(x7))
    if x11!=temp: iskeytrue=False
    if iskeytrue==False : print(9, "killniggers")
    if int(x6)+int(x7)>int(x12): iskeytrue=False
    if iskeytrue==False : print(10, "killniggers")
    print(iskeytrue)
    return iskeytrue


def terminal(userdata):
    noexec=False
    adv=False
    import time
    os.system("cls")
    def tprint(datatoprint):
        import time
        local_time = time.localtime()
        time = time.strftime("%H:%M:%S", local_time)
        print(f"[{time}]:{datatoprint}")
        
    print("Terminal v2.0 ШНХos by dimentodd")
    local_time = time.localtime()
    time = time.strftime("%H:%M:%S", local_time)
    print(f"[{time}]TERMINAL ШНХos start")
    while True:
        action=input(f"[{time}]:")
        
        if action.find("userdata")!=-1 and adv==False:
            tprint("Отказанно в доступе")
            noexec=True
            
        if action.find("adv")!=-1:
            key=input("Введите уневирсальный ключ для открытия продвинутых функций : ")
            iskeytrue=keycheck(key)
        
        if noexec==True:
            noexec=False
        else:
            try:
                exec(action)
            except Exception as error:
                import time
                local_time = time.localtime()
                time = time.strftime("%H:%M:%S", local_time)
                print(f"[{time}]:При обработке комманды произошла ошибка: {error}")
        
profiles()
