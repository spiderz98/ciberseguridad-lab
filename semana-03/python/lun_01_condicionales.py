puerto = 8080

if puerto == 80:
    print('HTTP')

if puerto != 443:
    print('no es 443')

if puerto < 1024:
    print('puerto bajo')
else:
    print('puerto alto')

if puerto == 21:
    print('FTP')
elif puerto == 22: 
    print('SSH')
elif puerto == 80:
    print('HTTP')
else:
    print('otro')

print(puerto >= 80, puerto <= 80, puerto > 80)
