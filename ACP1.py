import os

def shut_down():
    if os.name == 'nt':
        os.system("shutdown /s /t 0")
    else:
        os.system("shutdown now")

shut_down()