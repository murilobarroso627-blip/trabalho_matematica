# trabalho_matematica

Calculadora com menu em Python e operações implementadas em C.

## Como executar

No Linux, gere a biblioteca compartilhada a partir do código-fonte:

```bash
gcc -shared -fPIC -o calculadora.so calculadora.c -lm
python3 menu.py
```

O arquivo `calculadora.so` é gerado localmente e não é versionado; ele pode ser recriado a qualquer momento com o comando acima.
