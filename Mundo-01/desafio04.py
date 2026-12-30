n = input('Digite alguma coisa :')
print('{} é {}:'.format(n,type(n)) )

if n.isalpha():
    print ('{} é alfabetico'.format(n))
else:
    print ('{} não é alfabetico'.format(n))
if n.isnumeric():
    print ('{} é númerico'.format(n))
else:
    print ('{} não é númerico'.format(n))
if n.isascii():
    print ('{} está em formato ASCII'.format(n))
else:
    print ('{} não está em formato ASCII'.format(n))
if n.isdecimal():
    print ('{} é decimal'.format(n))
else:
    print ('{} não  é decimal'.format(n))
if n.isalnum():
    print ('{} é alfanumerico'.format(n))
else:
    print ('{} não é alfanumerico'.format(n))
if n.isdigit():
    print ('{} é composto apenas por digitos'.format(n))
else:
    print ('{} não é composto apenas por digitos'.format(n))
if n.isupper():
    print ('{} está em maiusculas'.format(n))
else:
    print ('{} não está em maiusculas'.format(n))
if n.islower():
    print ('{} está em minusculas'.format(n))
else:
    print ('{} não está em minusculas'.format(n))
if n.isprintable():
    print ('{} pode ser impresso no console'.format(n))
else:
    print ('{} não pode ser impresso no console'.format(n))
if n.istitle():
    print ('{} é um titulo'.format(n))
else:
    print ('{} não é um titulo'.format(n))
