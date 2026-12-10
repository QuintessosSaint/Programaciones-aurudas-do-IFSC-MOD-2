var matriz = [
    [15, 40, 75],
    [55, 85, 30],
    [90, 10, 45]
];

var somaTotal = 0;
var totalElementos = 9;

para (var i = 0; i < 3; i = i + 1) {
    para (var j = 0; j < 3; j = j + 1) {
        somaTotal = somaTotal + matriz[i][j];
    }
}

var media = somaTotal / totalElementos;
escreva(media);