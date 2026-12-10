var numeros = [];

para (var i = 0; i < 10; i = i + 1) {
    numeros[i] = aleatório_entre(0, 100);
}

escreva("tá aí os número piazote: ");
escreva(numeros);

var j = 0;
var x = 0;

para (var i = 0; i < 10; i = i + 1) {
    para (j = 0; j < 9; j = j + 1) {
        se (numeros[j] > numeros[j + 1]) {
            x = numeros[j];
            numeros[j] = numeros[j + 1];
            numeros[j + 1] = x;
        }
    }
}

escreva("aí ó os numero ordem crescente: ");
escreva(numeros);