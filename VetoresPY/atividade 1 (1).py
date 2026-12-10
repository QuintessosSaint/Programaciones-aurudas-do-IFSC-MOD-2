var numeros = [];
var quantidadeP = 0;

para (var i = 0; i < 20; i = i + 1) {

    numeros[i] = aleatório_entre(0, 100);
}

escreva("tá aí os número piazote: ");
escreva(numeros);

para (var x = 0; x < 20; x = x + 1) {
    se (numeros[x] % 2 == 0) {
        quantidadeP = quantidadeP + 1;
    }
}

escreva("A quantidade de valores pares é: " + texto(quantidadeP));