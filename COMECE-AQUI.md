# Nexum Workbench — projeto fonte

**Autor: Davi P. Souza**

Este pacote reúne o aplicativo desktop, o cliente Android, os motores científicos,
os testes, os exemplos e as receitas de distribuição. Extraia a pasta inteira
antes de executar os comandos. O ZIP de fontes não é um instalador: as dependências
abaixo precisam ser instaladas na primeira execução.

## Escolha como usar

| Objetivo | Caminho |
| --- | --- |
| Usar toda a bancada (projetos, dados, estruturas, experimentos) | Aplicativo desktop GTK |
| Calcular no Android sem rede | Cliente em `android/`; 43 calculadoras e caderno |
| Reproduzir um cálculo por script | `python -m nexum.cli` |
| Verificar o código e resultados | `python scripts/validate.py` |
| Gerar novamente este ZIP | `python scripts/package_source.py --validation` |

## Linux: Ubuntu/Debian

Instale os componentes gráficos e crie o ambiente Python na pasta extraída:

```bash
sudo apt-get update
sudo apt-get install python3-venv python3-dev python3-gi python3-gi-cairo gir1.2-gtk-4.0 gir1.2-adw-1 libgl1
python3 -m venv --system-site-packages .venv
.venv/bin/python -m pip install -r requirements.txt
bash run.sh
```

Use Python 3.12 ou 3.13 e GTK 4.12 ou superior. No Fedora, use
`bash install-fedora.sh` e depois `bash run.sh`.

## Windows

Execute `install-windows.cmd` e depois `run-windows.cmd`. O instalador de
ambiente utiliza MSYS2 para GTK e um Python separado para química. O roteiro
completo e as ferramentas de diagnóstico estão em
[Distribuição Windows](docs/distribution/windows.md).

## macOS

Com Conda/Miniforge disponível:

```bash
conda env create -f packaging/macos/environment.yml
conda activate nexum-build
python -m nexum.main
```

A paisagem é fornecida também em PNG para que a abertura da janela não dependa
do carregador SVG do sistema. O SVG editável original permanece no projeto.

## Android

Abra `android/` no Android Studio com JDK 17, SDK 35 e Gradle 8.9.
Também é possível usar Gradle 8.9 instalado na linha de comando:

```bash
gradle -p android assembleDebug lintDebug
gradle -p android connectedDebugAndroidTest
```

O APK de teste é gerado em `android/app/build/outputs/apk/debug/`.
O segundo comando exige um emulador ou aparelho conectado. Para assinatura de
produção e publicação, consulte [Android](docs/distribution/android.md).
O cliente Android ainda não contém o laboratório completo nem o visualizador 3D
do desktop; não o considere equivalente à edição desktop.

## Primeiro cálculo reproduzível, sem GTK

As calculadoras básicas também funcionam pela linha de comando. Use o Python
do ambiente criado acima ou um Python 3.12/3.13:

```bash
python -m nexum.cli list
python -m nexum.cli example dilution --output entradas.json
python -m nexum.cli calculate dilution entradas.json --output resultado.json
```

O exemplo deve produzir **100 mL** de volume final a partir de 10 mL de uma
solução 1 mol/L, diluída até 0,1 mol/L. Os valores iniciais são exemplos, não dados
medidos. O registro guarda entradas, unidades, versão, hipóteses e resultado.
Um cálculo inválido não substitui o arquivo de resultado existente.

## Primeiro projeto desktop

1. Abra **Trabalhar em um projeto** na tela inicial.
2. Abra o exemplo **UV-Vis: concentração desconhecida**.
3. Leia a pergunta e identifique os dados como simulados.
4. Envie a série para calibração; confira inclinação, resíduos e faixa do ajuste.
5. Registre o resultado, salve o `.nexum7`, reabra e exporte o relatório HTML.

Consulte [Laboratório](docs/user/laboratory.md) para dados reais, incertezas,
planejamento, projetos e relatórios. As 43 calculadoras têm finalidade,
interpretação e limites no formulário. Uma referência de uso também está em
[Catálogo guiado](docs/user/calculators.md).

## Verificação e integridade

```bash
python scripts/validate.py
python scripts/check_project.py
python scripts/update_catalog.py --check
python -m compileall -q nexum scripts packaging tests
```

A suíte grava `build/validation/summary.json` e `tests.txt`, incluindo testes
ignorados. Sem sessão gráfica, os testes GTK são ignorados e não contam como
aprovados. Quando incluída no ZIP, `validation/` contém a execução registrada
no momento da entrega. `SOURCE-MANIFEST.json` lista o SHA-256 de cada arquivo.

## Alcance da entrega

O código desktop completo está incluído, com as funções existentes preservadas.
As correções e ampliações não significam reescrita integral de cada módulo.
[Testes e estado da entrega](docs/development/delivery-status.md) distingue
implementação, verificação numérica, testes de interface e validação experimental.
