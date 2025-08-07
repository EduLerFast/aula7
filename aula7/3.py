fruta = ['maça','banana','laranja','pitaya','mamao']

# print (f'todas as frutas =========> {fruta [-1]}')
# tamanho= len(fruta)
# print (f'o tamanho da lista é tamanho')
# print ('--------------')
# fruta[1]='uva'
# print(f'todas as frutas ===>{fruta}')
# fruta.insert(1,'abacaxi')
# print(f'lista atualizada ===>{fruta}')

print(fruta)
fruta.pop(1)
print(fruta)

frutanova= fruta.copy()
print (f'lista de frutas;;{fruta}')
print (f'lista de frutas novas;;{frutanova}')
#inserir item na frutanova
frutanova.append('melancia')
print (f'lista de frutas;;{fruta}')
print (f'lista de frutas novas;;{frutanova}')