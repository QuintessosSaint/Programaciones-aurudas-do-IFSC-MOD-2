var matriz = [
    [15, 40, 75],
    [55, 85, 30],
    [90, 10, 45]
];

var soma = 0;
var tamanho = 3;

para (var i = 0; i < tamanho; i = i + 1) {
    soma = soma + matriz[i][tamanho - 1 - i];
    
}

escreva(soma);