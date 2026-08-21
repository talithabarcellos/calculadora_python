#!/bin/bash

echo "Olá, $USER"
echo "Esse programa serve para abrir o arquivo calculadora.py"
echo "Para que isso aconteça é necessário que o arquivo da calculadora está na mesma pasta que esse programa"
echo "O diretório atual é $PWD"

echo "Agora vamos listar os arquivos presentes"
ls -l

echo "Agora vamos abrir o programa"
python3 ./calculadora.py