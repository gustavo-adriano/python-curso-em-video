altura = float(input('Qual a altura da parede ?'))
largura = float(input('Qual a largura da parede ?'))
area = altura*largura
print('A parede indicada possui {} m² , para pinta-la você irá gastar {} l de tinta , considerando um rendimento de 2m² por litro'.format(area,area/2))