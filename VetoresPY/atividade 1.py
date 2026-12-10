var numero = [];
var numeros = [];

var posicaoMenor = 0;

para (var i = 0; i < 20; i = i + 1) {
  numeros[i] = aleatório_entre(0, 100);
    
}
escreva("tá aí os número piazote: ");
escreva(numeros);

var menorValor = numeros[0];

para (var x = 1; x < 20; x = x + 1){
    se (numeros[x] < menorValor) {
        menorValor = numeros[x];
        
    }
}
escreva("O menor elemento lendário é: " + texto(menorValor)); 