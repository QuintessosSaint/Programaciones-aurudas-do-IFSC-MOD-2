var numeros = [];

para (var i = 0; i < 8; i = i + 1) {
    numeros[i] = aleatório_entre(0, 100);
}

escreva("receba aí o vetor original piazote: ");
escreva(numeros);

var x = 0;

para (var i = 0; i < 4; i = i + 1) {
    x = numeros[i];
    numeros[i] = numeros[7 - i];
    numeros[7 - i] = x;
}

escreva("receba aí o vetor invertido piazote: ");
escreva(numeros);