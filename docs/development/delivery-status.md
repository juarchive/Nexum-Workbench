# Estado verificável da entrega — 10 de novembro de 2026

Autor: Davi P. Souza.

## Conteúdo

Código desktop completo da série 7, cliente Android com 43 calculadoras offline,
exemplos, testes, receitas de empacotamento e documentação. O rebuild preserva
módulos existentes; não é uma reescrita integral de todos os arquivos.

## Correções desta entrega

- A paisagem passa a ser carregada de PNG, eliminando a falha de abertura no
  macOS sem suporte SVG instalado. A fonte SVG editável é mantida.
- O teste Android aguarda a inicialização feita por PyApplication e não disputa
  a criação do runtime Python. Capturas de teste são preservadas fora da pasta
  removida pelo processo de desinstalação do runner.
- A calibração OLS usa centralização e escala; intervalos de X com origem grande
  deixam de perder precisão por uso de equações normais sem condicionamento.
- O cálculo de incerteza inversa é preservado e testado por solução analítica.
- Cada calculadora recebe interpretação específica. Há um catálogo guiado e
  entrada de uso pelo problema químico.
- A linha de comando permite exportar registros reproduzíveis sem GTK e preserva
  um resultado existente quando o novo cálculo falha.
- O empacotador de fontes inclui um manifesto SHA-256 e verifica cada arquivo
  extraído do ZIP; exclui ambientes, caches, chaves e configurações locais.

## Evidências

O relatório `validation/summary.json` dentro do ZIP, quando incluído, informa a
execução local efetiva, versões de dependências, falhas e testes ignorados.
O log correspondente permite identificar os casos exercitados. Os testes novos
comparam calibração com solução analítica, mudança de origem e conversão de
unidades; verificam preservação de arquivos e o conteúdo do pacote fonte.

A execução Android 42814383001 passou os três testes no emulador API 29,
incluindo os exemplos das 43 calculadoras e o fluxo de calcular, registrar e
invalidar uma saída. A coleta de imagens falhou depois dos testes; a correção
está nesta entrega. Consulte as execuções posteriores para o estado do pacote.

## Critérios ainda distintos de testes aprovados

- Concordância com referências analíticas e benchmarks numéricos não demonstra
  concordância experimental de todos os modelos.
- Android oferece calculadoras e caderno; o laboratório e o visualizador 3D
  completos permanecem na edição desktop.
- Compilar um APK de teste não equivale a assinar uma release de produção.
- Builds de macOS, Windows e Android precisam executar em seus ambientes. Um
  relatório Linux não é apresentado como validação desses instaladores.

A autoria e os documentos de licença existentes são preservados.
