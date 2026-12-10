var matriz = [
    [15, 40, 75],
    [55, 85, 30],
    [90, 10, 45]
];

para (var j = 0; j < 3; j = j + 1) {
    var somaColuna = 0;
    para (var i = 0; i < 3; i = i + 1) {
        somaColuna = somaColuna + matriz[i][j];
    }
    escreva(somaColuna);
}