metro = float(input('Digite o valor em metros a ser convertido: '))
cent = metro*100
milim = metro*1000
km = metro/1000
hm= metro /100
dam= metro /10
print('{} metros , tem {} centimetros e {} milimetros'.format(metro,cent,milim))
print('{}metros , equivalem a {}km , {}hm e {}dam'.format(metro,km,hm,dam))