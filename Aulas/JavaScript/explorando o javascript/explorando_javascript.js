//arrays
var series = [];
series[2] = "game of anatomy";
series[0] = "the walking things";
series[3] = "strange thrones";

var medalhadeprata = series[2];
console.log(medalhadeprata);

var series2 = series;
var series2 = series.splice();

var lista = []
lista["series"] = ["game of anatomy", "the walking things", "strange thrones"];
lista["filmes"] = [];
lista["filmes"] [0] = "infinite league";
lista["filmes"] [1] = "justice war";
console.log(lista["series"][1]);
console.log(lista["filmes"][1]);

//estrutura condicional
var tratamento = 'senhor';

if(tratamento == 'senhor'){
    document.writeln('bem-vindo!')
}
else{
    document.writeln("bem-vinda!")
}

var hora = 15;

if(hora < 12){
    document.writeln('bom dia!');
}
else if(hora < 18){
    document.writeln("boa tarde!");
}
else{
    document.writeln('boa noite!');
}

var opcao = Number(prompt("Digite a opção:"));
var saldo = 1000;
var conta = saldo;
var x = 100;

switch (opcao) {
    case 1:
        document.writeln('Seu saldo é ' + conta);
        break;
    case 2:
        document.writeln('Adicionando ' + x + ' reais');
        conta += x;
        break;
    case 3:
        document.writeln('Saque: ' + x + ' reais');
        conta -= x;
        break;
    default:
        document.writeln('Realizando o logout');
}

var x = 10;
x+=90;

var x = 4;
x++;

var y = 3;
y--;

var resultado = x**y;

document.writeln(resultado);
