print('Conjuntos em Python')
print('1. Union (união)')
conjunto_a = {22, 44}
conjunto_b = {33, 70}
#union = conjunto_a | conjunto_b,   retorna os elementos que estão em pelo menos um dos conjuntos,faz uma união entre eles.
uniao = conjunto_a.union(conjunto_b)
print(uniao)

print('-' * 30)
#intersection = conjunto_a.intersection(conjunto_b), retorna os elementos que estão em ambos os conjuntos.
print('2. Intersection (interseção)')
conjunto_c = {22, 33, 44, 55, 66}
conjunto_d = {33, 44, 55, 77, 88}

intersecao = conjunto_c.intersection(conjunto_d)
print(intersecao)
print('-' * 30)

#difference = conjunto_e.difference(conjunto_f), retorna os elementos que estão no conjunto e, mas não no conjunto f
print('3. Difference (diferença)')
conjunto_e = {22, 33, 44, 55, 66}
conjunto_f = {33, 44, 55, 77, 88}

diferenca = conjunto_e.difference(conjunto_f)
print(diferenca)

print('-' * 30)
#symmetric_difference = conjunto_g.symmetric_difference(conjunto_h), retorna os elementos que estão em um conjunto ou outro, mas não em ambos.
print('4. Symmetric Difference (diferença simétrica)')
conjunto_g = {22, 33, 44, 55, 66}
conjunto_h = {33, 44, 55, 77, 88}   

diferenca_simetrica = conjunto_g.symmetric_difference(conjunto_h)
print(diferenca_simetrica)
print('-' * 30)

#issubset = conjunto_i.issubset(conjunto_j), todos o conjunto de i tem no conjunto j, se for verdadeiro retorna True, se não retorna False.
print('5. Subset (subconjunto)')
conjunto_i = {22, 33, 44}
conjunto_j = {22, 33, 44, 55, 66}

conjunto_i.issubset(conjunto_j) #true, pois todos os elementos do conjunto i estão no conjunto j.
conjunto_j.issubset(conjunto_i) #false, pois o conjunto j tem elementos que não estão no conjunto i.

subconjunto = conjunto_i.issubset(conjunto_j)
print(subconjunto)
print('-' * 30)

#issdisjoint = conjunto_k.isdisjoint(conjunto_l), retorna True se não houver elementos em comum entre os conjuntos, caso contrário retorna False.
print('6. Disjoint (disjunto)')

conjunto_k = {22, 33, 44}
conjunto_l = {55, 79, 77}
conjunto_m = {88, 99, 44}

conjunto_k.isdisjoint(conjunto_l) #true, pois não há elementos em comum entre os conjuntos k e l.
conjunto_l.isdisjoint(conjunto_k) #true, pois não há elementos em comum entre os conjuntos l e k.
conjunto_k.isdisjoint(conjunto_m) #false, pois há elementos em comum entre os conjuntos k e m.

disjunto = conjunto_k.isdisjoint(conjunto_l)
print(disjunto)
print('-' * 30)

#add = conjunto_n.add(99), adiciona o elemento 99 ao conjunto n.
print('7. Add (adicionar elemento ao sorteio(conjunto))')
sorteio = {22, 33, 44}
sorteio.add(99)
sorteio.add(4)

print(sorteio)

print('-' * 30)
#clear = sorteio.clear(), remove todos os elementos do conjunto sorteio.
print('8. Clear (limpar conjunto)')
sorteio.clear()
print(sorteio)

#copy = sorteio.copy(), cria uma cópia do conjunto sorteio.
print('9. Copy (copiar conjunto)')
sorteio = {22, 33, 44}
sorteio_copiado = sorteio.copy()
print(sorteio_copiado)

#remove = sorteio.remove(33), remove o elemento 33 do conjunto sorteio.
print('10. Remove (remover elemento do conjunto)')
sorteio.remove(33)
print(sorteio)

#discard = sorteio.discard(44), remove o elemento 44 do conjunto sorteio, se o elemento não existir no conjunto, não gera erro.
print('11. Discard (remover elemento do conjunto sem gerar erro)')
sorteio.discard(44)
print(sorteio)

#pop = sorteio.pop(), remove um elemento aleatório do conjunto sorteio.
print('12. Pop (remover elemento aleatório do conjunto)')
sorteio.pop()
print(sorteio)

#len = len(sorteio), retorna o número de elementos do conjunto sorteio.
print('13. Len (tamanho do conjunto)')
tamanho = len(sorteio)
print(tamanho)

#in = 22 in sorteio, verifica se o elemento 22 está no conjunto sorteio, retorna True se estiver, False se não estiver.
print('14. In (verificar se o elemento está no conjunto)')
elemento_esta_no_conjunto = 22 in sorteio
print(elemento_esta_no_conjunto)

