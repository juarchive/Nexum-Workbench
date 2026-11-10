# Calculadoras: guia de escolha e interpretação

Autor: Davi P. Souza. Os exemplos são editáveis e não representam medições.

## Massa molar (`molar`)

**Estequiometria** — Descobrir a massa de um mol a partir da fórmula química.

Preencha as entradas nas unidades indicadas. Use ponto decimal; listas seguem o formato do exemplo.

| Entrada | Exemplo |
| --- | --- |
| Fórmula | `CuSO4·5H2O` |

**Interpretação:** A massa molar soma as massas atômicas de todos os átomos, incluindo a água de hidratação. A unidade é g/mol; não é a massa monoisotópica de um espectro.

**Limites:** Massa molar por composição e valores atômicos representativos.

## Balanceamento (`balance`)

**Estequiometria** — Ajustar os coeficientes de uma reação para conservar os átomos.

Preencha as entradas nas unidades indicadas. Use ponto decimal; listas seguem o formato do exemplo.

| Entrada | Exemplo |
| --- | --- |
| Equação | `C3H8 + O2 -> CO2 + H2O` |

**Interpretação:** Os coeficientes conservam cada elemento. Balancear não demonstra que a reação ocorre, nem sua velocidade ou rendimento.

**Limites:** Conservação elementar para equações moleculares neutras.

## Reagente → produto (`stoichiometry`)

**Estequiometria** — Estimar quanto produto obter a partir da massa do reagente limitante.

Preencha as entradas nas unidades indicadas. Use ponto decimal; listas seguem o formato do exemplo.

| Entrada | Exemplo |
| --- | --- |
| Equação | `H2 + O2 -> H2O` |
| Reagente | `H2` |
| Massa reagente (g) | `4.032` |
| Produto | `H2O` |
| Rendimento (%) | `100` |

**Interpretação:** O resultado pressupõe que o reagente informado é limitante e os demais estão disponíveis. O rendimento multiplica a massa teórica.

**Limites:** Estequiometria exata após definir reação e reagente limitante.

## Fórmula empírica e molecular (`empirical`)

**Estequiometria** — Inferir a proporção de átomos a partir da composição percentual.

Preencha as entradas nas unidades indicadas. Use ponto decimal; listas seguem o formato do exemplo.

| Entrada | Exemplo |
| --- | --- |
| Composição | `C:40,H:6.71,O:53.29` |
| Massa molar experimental (opcional) | `180.156` |

**Interpretação:** A fórmula empírica é uma razão inteira aproximada. Compare a composição reconstruída e a massa molar com a incerteza dos dados.

**Limites:** Inferência de razões inteiras a partir de composição experimental.

## Calorimetria (`calorimetry`)

**Termodinâmica** — Estimar o calor necessário para aquecer ou resfriar uma amostra.

Preencha as entradas nas unidades indicadas. Use ponto decimal; listas seguem o formato do exemplo.

| Entrada | Exemplo |
| --- | --- |
| Massa (g) | `100` |
| cₚ (J/g·K) | `4.184` |
| T inicial (°C) | `20` |
| T final (°C) | `45` |

**Interpretação:** Calor positivo indica aquecimento da amostra; negativo indica resfriamento.

**Limites:** q=mcₚΔT com cₚ constante no intervalo.

## Gibbs e constante K (`reaction`)

**Termodinâmica** — Avaliar ΔG e a constante de equilíbrio em uma temperatura.

Preencha as entradas nas unidades indicadas. Use ponto decimal; listas seguem o formato do exemplo.

| Entrada | Exemplo |
| --- | --- |
| ΔH (kJ/mol) | `-92.4` |
| ΔS (J/mol·K) | `-198.3` |
| T (K) | `298.15` |

**Interpretação:** ΔG negativo favorece o sentido direto nas condições do modelo. K não informa velocidade e depende do estado padrão escolhido.

**Limites:** ΔH e ΔS constantes com a temperatura informada.

## Lei de Hess (`hess`)

**Termodinâmica** — Combinar entalpias de etapas para obter a entalpia da reação global.

Preencha as entradas nas unidades indicadas. Use ponto decimal; listas seguem o formato do exemplo.

| Entrada | Exemplo |
| --- | --- |
| Etapas | `1:-393.5;-1:-283.0` |

**Interpretação:** Inverter uma etapa troca o sinal de ΔH; multiplicar seus coeficientes multiplica ΔH. Confira se as etapas somadas representam a reação pretendida.

**Limites:** Combinação linear de entalpias fornecidas.

## Clausius–Clapeyron (`clapeyron`)

**Termodinâmica** — Estimar como a pressão de vapor varia com a temperatura.

Preencha as entradas nas unidades indicadas. Use ponto decimal; listas seguem o formato do exemplo.

| Entrada | Exemplo |
| --- | --- |
| P₁ | `1` |
| T₁ (K) | `373.15` |
| T₂ (K) | `343.15` |
| ΔHvap (J/mol) | `40650` |

**Interpretação:** P₂ tem a mesma unidade de P₁. Extrapolar para longe das temperaturas informadas pode invalidar a hipótese de entalpia constante.

**Limites:** Vapor ideal e ΔH_vap constante.

## Arrhenius entre duas temperaturas (`arrhenius`)

**Termodinâmica** — Estimar como uma constante de velocidade muda ao aquecer.

Preencha as entradas nas unidades indicadas. Use ponto decimal; listas seguem o formato do exemplo.

| Entrada | Exemplo |
| --- | --- |
| k₁ | `1.0` |
| T₁ (K) | `298.15` |
| T₂ (K) | `323.15` |
| Eₐ (kJ/mol) | `50` |

**Interpretação:** k₂ tem a mesma unidade de k₁. Uma mudança de mecanismo ou de fase impede extrapolação simples pela mesma energia de ativação.

**Limites:** Eₐ constante e mecanismo invariável no intervalo.

## Lei dos gases ideais (`ideal`)

**Gases ideais e reais** — Calcular pressão, volume, quantidade de matéria ou temperatura de um gás ideal.

Deixe exatamente uma das quatro grandezas vazia.

| Entrada | Exemplo |
| --- | --- |
| P (atm) | `1` |
| V (L) | `` |
| n (mol) | `1` |
| T (K) | `298.15` |

**Interpretação:** A saída é a única grandeza deixada vazia. Gases densos podem exigir outro modelo.

**Limites:** Gás ideal, Z=1.

## Gases reais (`real`)

**Gases ideais e reais** — Estimar a pressão incluindo interações e volume molecular.

Preencha as entradas nas unidades indicadas. Use ponto decimal; listas seguem o formato do exemplo.

| Entrada | Exemplo |
| --- | --- |
| Modelo | `van der Waals` |
| n (mol) | `1` |
| V (L) | `1` |
| T (K) | `300` |
| a | `3.592` |
| b | `0.04267` |

**Interpretação:** Os parâmetros a e b precisam corresponder à equação escolhida e às unidades usadas.

**Limites:** van der Waals/Redlich–Kwong; sem equilíbrio de fases.

## Preparo e concentração (`concentration`)

**Soluções** — Converter massa de soluto e volume final em concentração.

Preencha as entradas nas unidades indicadas. Use ponto decimal; listas seguem o formato do exemplo.

| Entrada | Exemplo |
| --- | --- |
| Massa soluto (g) | `5.844` |
| Massa molar (g/mol) | `58.44` |
| Volume solução (L) | `1` |

**Interpretação:** Use o volume final da solução, e não o volume de solvente adicionado. A massa molar deve corresponder à forma química pesada.

**Limites:** Balanço de quantidade de matéria e volume informado.

## Diluição (`dilution`)

**Soluções** — Determinar o volume final de uma diluição que conserva o soluto.

Preencha as entradas nas unidades indicadas. Use ponto decimal; listas seguem o formato do exemplo.

| Entrada | Exemplo |
| --- | --- |
| C₁ (mol/L) | `1` |
| V₁ (mL) | `10` |
| C₂ (mol/L) | `0.1` |

**Interpretação:** V₂ é o volume final. A diferença V₂−V₁ é uma estimativa do solvente a adicionar quando os volumes podem ser tratados como aditivos.

**Limites:** Soluto conservado e volumes tratados como aditivos.

## Propriedades coligativas (`colligative`)

**Soluções** — Estimar alteração de ebulição, congelamento ou pressão osmótica.

Preencha as entradas nas unidades indicadas. Use ponto decimal; listas seguem o formato do exemplo.

| Entrada | Exemplo |
| --- | --- |
| Modo | `ebulição` |
| Fator de van’t Hoff i | `1` |
| Molalidade (mol/kg) | `1` |
| Kb (K·kg/mol) | `0.512` |
| Kf (K·kg/mol) | `1.86` |
| Molaridade para osmose | `1` |
| T para osmose (K) | `298.15` |

**Interpretação:** Elevação e depressão são diferenças de temperatura positivas. Molalidade usa massa de solvente; osmose usa molaridade da solução.

**Limites:** Solução ideal diluída e fator i efetivo informado.

## Conversão Kc ⇄ Kp (`constants`)

**Equilíbrio e pH** — Converter constantes expressas em concentrações e pressões.

Preencha as entradas nas unidades indicadas. Use ponto decimal; listas seguem o formato do exemplo.

| Entrada | Exemplo |
| --- | --- |
| Constante de origem | `10` |
| Δn gasoso | `-2` |
| T (K) | `298.15` |
| Direção | `Kc -> Kp` |

**Interpretação:** Δn é a soma dos coeficientes gasosos dos produtos menos a dos reagentes. Estados padrão e unidades precisam ser consistentes.

**Limites:** Conversão Kc/Kp sob estados padrão e gás ideal declarados.

## Tabela ICE (`ice`)

**Equilíbrio e pH** — Calcular concentrações de equilíbrio para a reação específica A + B ⇌ C.

Preencha as entradas nas unidades indicadas. Use ponto decimal; listas seguem o formato do exemplo.

| Entrada | Exemplo |
| --- | --- |
| Kc | `4` |
| [A]₀ | `1` |
| [B]₀ | `1` |
| [C]₀ | `0` |

**Interpretação:** As concentrações finais devem ser não negativas e satisfazer [C]/([A][B]) = Kc no modelo A+B⇌C.

**Limites:** Equilíbrio específico A+B⇌C em solução ideal.

## Ácidos e bases (`ph`)

**Equilíbrio e pH** — Estimar o pH de um ácido ou base monoprotônica em solução ideal.

Preencha as entradas nas unidades indicadas. Use ponto decimal; listas seguem o formato do exemplo.

| Entrada | Exemplo |
| --- | --- |
| Tipo | `ácido forte` |
| Concentração (mol/L) | `0.1` |
| Ka ou Kb (se fraco) | `1.8e-5` |

**Interpretação:** O pH calculado depende do modelo ideal a 25 °C; não substitui uma medição.

**Limites:** Balanço exato de concentração ideal; pH termodinâmico usa atividade.

## Tampão (`buffer`)

**Equilíbrio e pH** — Estimar o pH de um par ácido fraco e base conjugada.

Preencha as entradas nas unidades indicadas. Use ponto decimal; listas seguem o formato do exemplo.

| Entrada | Exemplo |
| --- | --- |
| pKa | `4.76` |
| [HA] | `0.1` |
| [A⁻] | `0.1` |

**Interpretação:** O balanço inclui dissociação e água. A expressão de Henderson–Hasselbalch é uma aproximação; o pH não informa sozinho a capacidade tampão.

**Limites:** Balanço exato de concentração ideal; atividades≈concentrações.

## Curva de titulação (`titration`)

**Equilíbrio e pH** — Simular o pH ao adicionar uma base forte a um ácido.

Preencha as entradas nas unidades indicadas. Use ponto decimal; listas seguem o formato do exemplo.

| Entrada | Exemplo |
| --- | --- |
| Modelo | `ácido forte` |
| C ácido (mol/L) | `0.1` |
| V ácido (mL) | `25` |
| C base (mol/L) | `0.1` |
| V base adicionado (mL) | `25` |
| pKa (ácido fraco) | `4.76` |

**Interpretação:** O marcador de equivalência representa igualdade estequiométrica. O pH na equivalência de ácido fraco não é necessariamente 7.

**Limites:** Balanços de matéria/carga ideais a 25 °C.

## Especiação ácido-base (`speciation`)

**Equilíbrio e pH** — Ver a proporção das formas HA e A⁻ em determinado pH.

Preencha as entradas nas unidades indicadas. Use ponto decimal; listas seguem o formato do exemplo.

| Entrada | Exemplo |
| --- | --- |
| pKa | `4.76` |
| pH de interesse | `4.76` |
| pH mínimo do gráfico | `0` |
| pH máximo do gráfico | `14` |

**Interpretação:** As frações de HA e A⁻ somam 1. No pH=pKa, as frações são iguais no modelo ideal monoprótico.

**Limites:** Ácido monoprótico ideal.

## Leis cinéticas integradas (`kinetics`)

**Cinética química** — Prever concentração e meia-vida para uma lei cinética escolhida.

Preencha as entradas nas unidades indicadas. Use ponto decimal; listas seguem o formato do exemplo.

| Entrada | Exemplo |
| --- | --- |
| Ordem | `1` |
| [A]₀ (mol/L) | `1` |
| k | `0.0693147` |
| Tempo avaliado (s) | `10` |
| Duração do gráfico (s) | `40` |

**Interpretação:** A ordem é uma hipótese fornecida, não um mecanismo identificado pelo programa.

**Limites:** Lei integrada de uma única ordem e k constante.

## Célula e Nernst (`cell`)

**Eletroquímica** — Calcular potencial de uma célula usando potenciais de redução e quociente reacional.

Preencha as entradas nas unidades indicadas. Use ponto decimal; listas seguem o formato do exemplo.

| Entrada | Exemplo |
| --- | --- |
| E° cátodo (V) | `0.34` |
| E° ânodo (V) | `-0.76` |
| n elétrons | `2` |
| Q | `1` |
| T (K) | `298.15` |

**Interpretação:** Use potenciais de redução para ambos os eletrodos. Q deve usar atividades.

**Limites:** Nernst é termodinâmico; Q deve ser construído com atividades.

## Eletrólise · Faraday (`faraday`)

**Eletroquímica** — Estimar a massa depositada por uma corrente elétrica.

Preencha as entradas nas unidades indicadas. Use ponto decimal; listas seguem o formato do exemplo.

| Entrada | Exemplo |
| --- | --- |
| Corrente (A) | `2` |
| Tempo (s) | `3600` |
| z elétrons | `2` |
| M (g/mol) | `63.546` |
| Eficiência (%) | `100` |

**Interpretação:** A massa depende da carga total I×t, do número de elétrons e da eficiência faradaica. Correntes paralelas reduzem a massa real.

**Limites:** Lei de Faraday com eficiência faradaica informada.

## Configuração eletrônica (`configuration`)

**Estrutura atômica** — Consultar a ocupação eletrônica de referência de um átomo ou íon.

Preencha as entradas nas unidades indicadas. Use ponto decimal; listas seguem o formato do exemplo.

| Entrada | Exemplo |
| --- | --- |
| Número atômico Z | `26` |
| Carga do íon | `0` |

**Interpretação:** A ocupação é uma referência de átomo ou íon isolado; não determina automaticamente ligações, estado de spin ou espectro de um composto.

**Limites:** Configuração orbital de referência; não é cálculo multieletrônico ab initio.

## Energia de fóton (`photon`)

**Estrutura atômica** — Converter comprimento de onda em frequência e energia por fóton.

Preencha as entradas nas unidades indicadas. Use ponto decimal; listas seguem o formato do exemplo.

| Entrada | Exemplo |
| --- | --- |
| λ (nm) | `500` |

**Interpretação:** A energia exibida é por fóton. Para converter em energia molar, multiplique pelo número de Avogadro.

**Limites:** Relações exatas E=hν=hc/λ com constantes definidas.

## Efeito fotoelétrico (`photoelectric`)

**Estrutura atômica** — Verificar se a luz pode ejetar elétrons de um material.

Preencha as entradas nas unidades indicadas. Use ponto decimal; listas seguem o formato do exemplo.

| Entrada | Exemplo |
| --- | --- |
| λ (nm) | `300` |
| Função trabalho φ (eV) | `2.3` |

**Interpretação:** A emissão exige energia do fóton maior que a função trabalho. Intensidade luminosa não substitui essa condição de energia.

**Limites:** Modelo de Einstein com função trabalho informada.

## Transições de Bohr (`bohr`)

**Estrutura atômica** — Calcular uma transição eletrônica em uma espécie com um único elétron.

Preencha as entradas nas unidades indicadas. Use ponto decimal; listas seguem o formato do exemplo.

| Entrada | Exemplo |
| --- | --- |
| n inicial | `3` |
| n final | `2` |
| Z nuclear | `1` |

**Interpretação:** n inicial maior que n final representa emissão; o inverso representa absorção. O modelo é aplicável a espécies de um elétron.

**Limites:** Somente espécies hidrogenoides de um elétron.

## Beer–Lambert (`beer`)

**Espectroscopia** — Prever absorbância a partir de concentração, caminho óptico e absortividade.

Preencha as entradas nas unidades indicadas. Use ponto decimal; listas seguem o formato do exemplo.

| Entrada | Exemplo |
| --- | --- |
| ε (L/mol·cm) | `100` |
| b (cm) | `1` |
| c (mol/L) | `0.002` |

**Interpretação:** A absorbância é adimensional e T=10^(−A). Uma reta simulada não comprova a linearidade do seu instrumento.

**Limites:** Beer–Lambert em meio homogêneo e faixa linear.

## Calibração e regressão (`regression`)

**Espectroscopia** — Ajustar uma reta aos pontos de calibração fornecidos.

Preencha as entradas nas unidades indicadas. Use ponto decimal; listas seguem o formato do exemplo.

| Entrada | Exemplo |
| --- | --- |
| Pontos | `0,0.01;1,1.02;2,2.01;3,3.03` |

**Interpretação:** R² não demonstra sozinho boa calibração; examine resíduos e faixa de uso.

**Limites:** OLS não ponderado; inferência estatística depende das hipóteses dos resíduos.

## Redes cristalinas cúbicas (`lattice`)

**Estado sólido** — Estimar densidade de um cristal cúbico pela célula unitária.

Preencha as entradas nas unidades indicadas. Use ponto decimal; listas seguem o formato do exemplo.

| Entrada | Exemplo |
| --- | --- |
| Rede | `fcc` |
| a (Å) | `3.615` |
| M (g/mol) | `63.546` |

**Interpretação:** A densidade usa a ocupação ideal SC, BCC ou FCC. Defeitos, composição e estrutura real podem alterar a densidade medida.

**Limites:** Célula cúbica ideal, ocupação completa.

## Lei de Bragg (`bragg`)

**Estado sólido** — Determinar espaçamento entre planos cristalinos a partir de difração.

Preencha as entradas nas unidades indicadas. Use ponto decimal; listas seguem o formato do exemplo.

| Entrada | Exemplo |
| --- | --- |
| λ (nm) | `0.15406` |
| θ (graus) | `22.5` |
| Ordem n | `1` |

**Interpretação:** Informe θ, não 2θ. Se o equipamento fornece 2θ, divida o ângulo por dois.

**Limites:** Geometria nλ=2d sinθ para os dados fornecidos.

## Decaimento e meia-vida (`decay`)

**Química nuclear** — Estimar a quantidade remanescente após decaimento exponencial.

Preencha as entradas nas unidades indicadas. Use ponto decimal; listas seguem o formato do exemplo.

| Entrada | Exemplo |
| --- | --- |
| Quantidade inicial | `100` |
| Tempo | `10` |
| Meia-vida | `10` |

**Interpretação:** Tempo e meia-vida devem usar a mesma unidade.

**Limites:** Lei exponencial macroscópica de decaimento.

## Transformação nuclear (`nuclear`)

**Química nuclear** — Conferir a mudança formal dos números de massa e atômico.

Preencha as entradas nas unidades indicadas. Use ponto decimal; listas seguem o formato do exemplo.

| Entrada | Exemplo |
| --- | --- |
| Número de massa A | `238` |
| Número atômico Z | `92` |
| Transformação | `alfa` |

**Interpretação:** A transformação conserva formalmente A e Z. Isso não estabelece estabilidade, probabilidade ou energia de decaimento.

**Limites:** Conserva A/Z; não prevê estabilidade, energia Q ou branching.

## Etanol · biomassa (`ethanol`)

**Química industrial** — Estimar etanol a partir de matéria fermentável em equivalente de glicose.

Preencha as entradas nas unidades indicadas. Use ponto decimal; listas seguem o formato do exemplo.

| Entrada | Exemplo |
| --- | --- |
| Massa de matéria-prima (kg) | `1000` |
| Fração mássica fermentável | `0.14` |
| Eficiência (%) | `90` |

**Interpretação:** A produção é um balanço ideal em equivalente de glicose. Composição real, subprodutos e perdas exigem um balanço experimental.

**Limites:** Balanço ideal em equivalente de glicose e eficiência informada.

## Brix e concentração (`brix`)

**Química industrial** — Calcular água a adicionar ou evaporar para alterar o teor de sólidos.

Preencha as entradas nas unidades indicadas. Use ponto decimal; listas seguem o formato do exemplo.

| Entrada | Exemplo |
| --- | --- |
| Massa inicial (kg) | `1000` |
| °Brix inicial | `15` |
| °Brix alvo | `65` |

**Interpretação:** O balanço supõe sólidos conservados. °Brix de misturas não açucaradas é uma indicação refratométrica, não uma fração universal de açúcar.

**Limites:** °Brix tratado como fração mássica idealizada de sólidos solúveis.

## Derivadas da titulação (`titration_derivatives`)

**Estequiometria** — Estimar a equivalência a partir de uma curva de titulação medida.

Preencha as entradas nas unidades indicadas. Use ponto decimal; listas seguem o formato do exemplo.

| Entrada | Exemplo |
| --- | --- |
| Volume (mL),pH; use ponto decimal | `20,2.65;23,3.05;24,3.39;24.5,3.69;25,7;25.5,10.99;26,11.29;27,11.59;30,11.96` |

**Interpretação:** O extremo da derivada estima a equivalência. Ruído, espaçamento e resolução volumétrica influenciam essa estimativa.

**Limites:** Diferenças divididas; derivação amplifica ruído; inflexão não certifica equivalência.

## Combustão de hidrocarbonetos (`combustion`)

**Química industrial** — Estimar consumo de ar e produtos na combustão de um hidrocarboneto.

Preencha as entradas nas unidades indicadas. Use ponto decimal; listas seguem o formato do exemplo.

| Entrada | Exemplo |
| --- | --- |
| Átomos de C | `8` |
| Átomos de H | `18` |
| Alimentação (kg/h) | `1700` |
| Conversão (%) | `72` |
| Excesso de ar (%) | `20` |

**Interpretação:** Confira o balanço de C, H e O. Combustão completa e composição ideal do ar não representam poluentes ou cinética de uma chama real.

**Limites:** Hidrocarboneto puro; fração convertida queima a CO₂ e H₂O; ar seco 21/79.

## Dimensionamento CSTR e PFR (`reactor`)

**Química industrial** — Dimensionar um reator ideal para uma conversão desejada.

Preencha as entradas nas unidades indicadas. Use ponto decimal; listas seguem o formato do exemplo.

| Entrada | Exemplo |
| --- | --- |
| k (s⁻¹) | `0.1` |
| Vazão (L/s) | `2` |
| Conversão (%) | `80` |

**Interpretação:** O volume depende do modelo ideal de mistura e da lei cinética. A conversão desejada deve estar dentro do domínio físico.

**Limites:** Reação de primeira ordem; regime permanente; densidade e temperatura constantes.

## Conversão de unidades espectrais (`spectral_units`)

**Espectroscopia** — Converter posições espectrais entre diferentes unidades.

Preencha as entradas nas unidades indicadas. Use ponto decimal; listas seguem o formato do exemplo.

| Entrada | Exemplo |
| --- | --- |
| Comprimento de onda no vácuo (nm) | `500` |

**Interpretação:** Comprimento de onda e número de onda são inversos. Uma conversão do eixo não transforma automaticamente a densidade de intensidade.

**Limites:** Conversões no vácuo com constantes SI definidas.

## Espectrometria de massas (`mass_spectrum`)

**Espectroscopia** — Calcular massas e relações massa/carga dentro do modelo informado.

Preencha as entradas nas unidades indicadas. Use ponto decimal; listas seguem o formato do exemplo.

| Entrada | Exemplo |
| --- | --- |
| m/z de referência (Th) | `195.0877` |
| m/z observado (Th) | `195.0880` |
| Largura FWHM (Th) | `0.002` |

**Interpretação:** A relação m/z depende da carga e da espécie especificada. Massa molar média e massa monoisotópica têm significados diferentes.

**Limites:** Mesmo íon e carga; resolução definida por FWHM.

## Perda de carga em tubulações (`pipe_loss`)

**Química industrial** — Estimar queda de pressão por atrito em um tubo circular.

Preencha as entradas nas unidades indicadas. Use ponto decimal; listas seguem o formato do exemplo.

| Entrada | Exemplo |
| --- | --- |
| Densidade (kg/m³) | `1000` |
| Viscosidade (Pa·s) | `0.001` |
| Diâmetro interno (m) | `0.05` |
| Comprimento (m) | `10` |
| Velocidade média (m/s) | `1` |
| Rugosidade absoluta (m) | `0.00001` |

**Interpretação:** A queda de pressão refere-se ao atrito no trecho modelado. Acessórios, diferenças de altura e bombas precisam de termos adicionais.

**Limites:** Darcy–Weisbach; laminar ou Haaland turbulento; sem transição nem perdas localizadas.

## Trocador de calor em contracorrente (`exchanger`)

**Química industrial** — Estimar potência térmica de um trocador ideal em contracorrente.

Preencha as entradas nas unidades indicadas. Use ponto decimal; listas seguem o formato do exemplo.

| Entrada | Exemplo |
| --- | --- |
| T quente entrada (°C) | `100` |
| T quente saída (°C) | `60` |
| T fria entrada (°C) | `20` |
| T fria saída (°C) | `40` |
| U (W/m²·K) | `500` |
| Área (m²) | `2` |

**Interpretação:** A potência usa a diferença média logarítmica e o produto UA. Confira o arranjo de escoamento e a consistência das temperaturas.

**Limites:** Contracorrente ideal, coeficiente global constante e F=1.

## Resolução cromatográfica (`chromatography`)

**Espectroscopia** — Avaliar separação de dois picos por tempos e larguras na linha de base.

Preencha as entradas nas unidades indicadas. Use ponto decimal; listas seguem o formato do exemplo.

| Entrada | Exemplo |
| --- | --- |
| Tempo morto (min) | `1` |
| tR primeiro pico (min) | `4` |
| tR segundo pico (min) | `5` |
| Largura na base 1 (min) | `0.5` |
| Largura na base 2 (min) | `0.6` |

**Interpretação:** A resolução usa larguras na linha de base, não larguras à meia altura. Picos assimétricos exigem cuidado adicional.

**Limites:** Larguras na base e tempos na mesma unidade; sem identificação química.
