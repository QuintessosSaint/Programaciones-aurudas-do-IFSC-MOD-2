// ===== Matriz base =====
var matriz = [
[15, 40, 75],
[55, 85, 30],
[90, 10, 45]
];


função somaDiagonalPrincipal(matriz) {
var soma = 0;

para (var i = 0; i < 3; i = i + 1) {
soma = soma + matriz[i][i];
}

retorna soma;
}


função somaDiagonalSecundaria(matriz) {
var soma = 0;

para (var i = 0; i < 3; i = i + 1) {
soma = soma + matriz[i][2 - i];
}

retorna soma;
}


função somaLinhas(matriz) {
var linha1 = matriz[0][0] + matriz[0][1] + matriz[0][2];
var linha2 = matriz[1][0] + matriz[1][1] + matriz[1][2];
var linha3 = matriz[2][0] + matriz[2][1] + matriz[2][2];

escreva('Linha 1: ' + texto(linha1));
escreva('Linha 2: ' + texto(linha2));
escreva('Linha 3: ' + texto(linha3));
}


função somaColunas(matriz) {
var coluna1 = matriz[0][0] + matriz[1][0] + matriz[2][0];
var coluna2 = matriz[0][1] + matriz[1][1] + matriz[2][1];
var coluna3 = matriz[0][2] + matriz[1][2] + matriz[2][2];

escreva('Coluna 1: ' + texto(coluna1));
escreva('Coluna 2: ' + texto(coluna2));
escreva('Coluna 3: ' + texto(coluna3));
}


função somaTodos(matriz) {
var soma = 0;

para (var i = 0; i < 3; i = i + 1) {
para (var j = 0; j < 3; j = j + 1) {
soma = soma + matriz[i][j];
}
}

retorna soma;
}


função mediaTodos(matriz) {
var soma = somaTodos(matriz);

retorna soma / 9;
}

//altera o valor ai pra escolher//
var opcao = 2;

escreva('===== MENU DE OPERACOES =====');
escreva('1 - Soma da diagonal principal');
escreva('2 - Soma da diagonal secundaria');
escreva('3 - Soma dos elementos de cada linha');
escreva('4 - Soma dos elementos de cada coluna');
escreva('5 - Soma de todos os elementos');
escreva('6 - Media de todos os elementos');
escreva('0 - Sair');



se (opcao == 1) {
escreva('Soma da diagonal principal:');
escreva(somaDiagonalPrincipal(matriz));
}

se (opcao == 2) {
escreva('Soma da diagonal secundaria:');
escreva(somaDiagonalSecundaria(matriz));
}

se (opcao == 3) {
somaLinhas(matriz);
}

se (opcao == 4) {
somaColunas(matriz);
}

se (opcao == 5) {
escreva('Soma de todos os elementos:');
escreva(somaTodos(matriz));
}

se (opcao == 6) {
escreva('Media de todos os elementos:');
escreva(mediaTodos(matriz));
}

se (opcao == 0) {
escreva('Programa encerrado!');
}

se (opcao < 0 ou opcao > 6) {
escreva('Opcao invalida!');
}