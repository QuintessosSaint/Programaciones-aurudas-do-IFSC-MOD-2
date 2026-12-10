var matriz = [
    [15, 40, 75],
    [55, 85, 30],
    [90, 10, 45]
];

para (var i = 0; i < 3; i = i + 1) {
    var somaLinha = 0;
    para (var j = 0; j < 3; j = j + 1) {
        somaLinha = somaLinha + matriz[i][j];
    }
    escreva(somaLinha);
}