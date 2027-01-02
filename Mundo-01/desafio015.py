dias = float((input('Por quantos dias o carro foi alugado ?')))
km = float((input('Quantos KM foram percorridos ?')))
preco = dias*60 + km*0.15
print('O preço a pagar pelo aluguel desse véiculo é de {:.2f}'.format(preco))