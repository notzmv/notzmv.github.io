#+TITLE: Curso Gradual de Aljamiado Português: Aprendendo o Alfabeto Perso-Árabe
#+AUTHOR: Umar
#+DATE: [2026-08-24 Mon]
#+FILETAGS: :aljamiado:curso:portugues:alfabeto:perso-arabe:iniciantes:

# Índice :toc:
- Bem-Vindo ao Curso Gradual
- Módulo 0: Fundamentos da Escrita Perso-Árabe
- Lição 1: Os Não-Conectores Fundamentais (ا, د, ر, ز, ژ, و)
- Lição 2: A Família do Bā (ب, پ, ت) e as 4 Posições Gráficas
- Lição 3: As Famílias do Jīm (ج, چ) e do Sīn (س, ش)
- Lição 4: As Letras de Alça e Gancho (ف, ك, غ, ل)
- Lição 5: Laços Circulares e Nasais (م, ن, ی)
- Lição 6: O Universo do He (ه) e Suas Complexidades Ortográficas
- Lição 7: Síntese de Leitura e Costura de Frases
- A Arte da Grafia Vocálica: Equilibrando Economia Ortográfica e Evitação de Ambiguidade
- O Sistema de Matres Lectionis para Encontros Vocálicos
- A Gênese do Sistema: Da Inspiração Persa à Hierarquia de Prioridades Ortográficas
- Matriz de formas posicionais

# Bem-Vindo ao Curso Gradual

#+BEGIN_EXPORT html
<div class="course-hero" style="background: linear-gradient(135deg, #0f172a 0%, #1e293b 100%); border: 1px solid #3b82f6; border-radius: 16px; padding: 2rem 1.5rem; text-align: center; margin: 1.5rem 0 2rem 0; box-shadow: 0 10px 30px rgba(0,0,0,0.4);">
  <h2 style="color: #60a5fa; margin-top: 0; font-size: 1.8rem;">🌱 Aprenda a Escrever Português no Alfabeto Perso-Árabe (Passo a Passo Lentamente)</h2>
  <p style="color: #94a3b8; max-width: 750px; margin: 0.8rem auto 1.2rem auto; font-size: 1.05rem; line-height: 1.6;">
    Este curso foi desenhado para ensinar <strong>letra por letra, posição por posição</strong>. Cada palavra é desconstruída ("desmontada") em suas letras componentes e costurada ("montada") novamente para que você compreenda a anatomia de cada conexão gráfica no <strong>Aljamiado Português</strong>.
  </p>
  <div style="display: flex; justify-content: center; gap: 1rem; flex-wrap: wrap; margin-top: 1rem;">
    <label class="font-picker">Fonte de leitura
      <select onchange="setBaseFont(this.selectedOptions[0])">
        <optgroup label="Caligráficas">
          <option value="Noto Naskh Arabic" data-name="Naskh">Naskh — traço arredondado, com vogais bem visíveis</option>
          <option value="Aref Ruqaa" data-name="Ruqʿa">Ruqʿa — escrita manual compacta</option>
          <option value="Amiri" data-name="Amiri">Amiri — naskh clássico de livros impressos</option>
        </optgroup>
        <optgroup label="Contemporâneas">
          <option value="Vazirmatn" data-name="Vazirmatn">Vazirmatn — traço simples e aberto</option>
          <option value="Cairo" data-name="Cairo">Cairo — letras largas de desenho geométrico</option>
          <option value="Tajawal" data-name="Tajawal">Tajawal — curvas suaves e traços uniformes</option>
          <option value="Noto Kufi Arabic" data-name="Kufi">Kufi — formas angulares e horizontais marcadas</option>
        </optgroup>
      </select>
    </label>
    <button id="toggle-nastaliq-btn" class="btn-big-toggle" onclick="toggleNastaliqVisibility()" style="background: #2563eb; color: #fff; border: none; padding: 0.75rem 1.5rem; border-radius: 8px; font-weight: 600; cursor: pointer;">
      Mostrar Nastaliq
    </button>
  </div>
</div>
#+END_EXPORT

## Por que Aljamiado Português?
- **Ponte Cognitiva**: Ao usar palavras em português que você já conhece (*boa*, *vida*, *paz*, *tudo*, *luz*), você aprende a conexão cursiva e as formas das letras sem o peso de decorar um vocabulário novo.
- **Familiaridade com o Alcorão e a Caligrafia**: Compreender a escrita ligada, o fluxo da direita para a esquerda e o papel dos diacríticos facilitará diretamente a sua leitura do Alcorão Sagrado e das línguas árabe, persa e urdu.
- **Aprendizado Passo a Passo (Desconstrução e Reconstrução)**: Nenhuma palavra aparece como um "bloco misterioso". Cada termo é acompanhado pela sua fórmula visual exata: ~Letra 1 + Letra 2 + Letra 3 = Palavra Final~.


#+BEGIN_EXPORT html
<div class="review-warning-box" style="background: rgba(245, 158, 11, 0.08); border: 1px solid #f59e0b; border-left: 5px solid #f59e0b; border-radius: 8px; padding: 1rem 1.25rem; margin: 1.5rem 0 2rem 0; color: #fef08a; font-size: 0.95rem; line-height: 1.5;">
  <div style="display: flex; align-items: flex-start; gap: 0.75rem;">
    <span style="font-size: 1.4rem; line-height: 1;">⚠️</span>
    <div>
      <strong style="color: #fbbf24;">Nota de Trabalho em Andamento (Em Revisão Humana):</strong>
      <p style="margin: 0.25rem 0 0 0; color: #fef08a; font-size: 0.92rem;">
        As transcrições e exemplos ortográficos apresentados nesta documentação são rascunhos em desenvolvimento ativo e <strong>ainda serão revisados e validados individualmente por revisores humanos</strong>. Este material não representa uma obra finalizada.
      </p>
    </div>
  </div>
</div>
#+END_EXPORT

# Módulo 0: Fundamentos da Escrita Perso-Árabe

O IPA representa uma leitura cuidada da cidade de São Paulo. Usamos [s] e [z] para o s em fim de sílaba, [tʃ] e [dʒ] para t e d diante de [i], [ɾ] em palavras como mar e [h] para o r forte. Nas frases, o s final pode soar [z] antes de vogal ou consoante sonora.

Antes de escrevermos as primeiras palavras, entenda os **quatro pilares visuais**:

1. **Direção da Escrita**: Escreve-se estritamente da **direita para a esquerda** ($\leftarrow$).
2. **Conexão Obrigatória**: Diferente do alfabeto latino, a maioria das letras no alfabeto perso-árabe **se conecta à letra seguinte e à anterior** na mesma palavra, formando uma escrita cursiva contínua.
3. **As Quatro Formas Posicionais**: Cada letra pode assumir até quatro formas de acordo com sua posição:
   - **Isolada**: Sozinha ou sem conexão antes/depois.
   - **Inicial**: No começo de um grupo de letras conectadas.
   - **Medial**: No meio de um grupo de letras conectadas.
   - **Final**: No fim de um grupo de letras conectadas.
4. **O Método do Desmontar e Montar**: Para dominar a leitura, dividimos cada palavra em três etapas:
   - *Passo A (Desconstrução)*: Identificar as letras na ordem da direita para a esquerda.
   - *Passo B (Posicionamento)*: Aplicar a forma gráfica correspondente (Isolada, Inicial, Medial, Final).
   - *Passo C (Reconstrução / Costura)*: Unir os traços em uma palavra fluida.


A forma depende das ligações, mesmo no meio da palavra. Em água (آغوة), o alif não se liga à esquerda e o ghayn assume forma inicial.

# Lição 1: Os Não-Conectores Fundamentais (ا, د, ر, ز, ژ, و)

Iniciamos com as **6 letras não-conectoras**. Elas são as mais simples de todo o alfabeto porque **nunca se conectam à letra seguinte à sua esquerda**. Portanto, elas possuem apenas duas formas práticas: **Isolada** e **Final** (conectada pela direita).

**As 6 Letras Não-Conectoras:**
- **Alif (`ا`)**: Haste vertical. Representa o som de *a* ou suporte inicial.
- **Dāl (`د`)**: Gancho angular. Representa o som de *d*.
- **Rā (`ر`)**: Curva descendente. Representa o som de *r* brando e *r* forte inicial (*rio* `ریو`, *rua* `روة`).
- **Zāy (`ز`)**: Idêntica a Rā, mas com 1 ponto em cima. Representa o som de *z*.
- **Žā (`ژ`)**: Idêntica a Rā, mas com 3 pontos em cima. Representa o som de *j de jogo*.
- **Waw (`و`)**: Gancho com laço superior. Representa os sons de *o*, *u*, *v* e semivogal *w*.

**Desconstrução e Reconstrução Passo a Passo (Posições Isolada e Final):**

#+BEGIN_EXPORT html
<div class="course-table-wrapper">
<table class="course-table">
  <thead>
    <tr>
      <th>Letra Alvo</th>
      <th>Forma Testada</th>
      <th>Português</th>
      <th>Letras Desconstruídas (Direita &rarr; Esquerda)</th>
      <th>Formas Posicionais Aplicadas</th>
      <th>Palavra Costurada (<span class="base-font-name">Naskh</span>)</th>
      <th class="nastaliq-col">Palavra Costurada (Nastaliq)</th>
      <th>IPA</th>
    </tr>
  </thead>
  <tbody>
    <tr><td><strong>ا</strong> (Alif)</td><td>Isolada</td><td>a</td><td><span class="aljamiado-naskh ar">ا</span></td><td>Alif isolada (<span class="aljamiado-naskh ar">ا</span>)</td><td><span class="aljamiado-naskh ar">ا</span></td><td class="nastaliq-col"><span class="aljamiado-nastaliq ar">ا</span></td><td><code>[a]</code></td></tr>
    <tr><td><strong>د</strong> (Dāl)</td><td>Isolada</td><td>da</td><td><span class="aljamiado-naskh ar">د</span> + <span class="aljamiado-naskh ar">ة</span></td><td>Dāl isolada (<span class="aljamiado-naskh ar">د</span>) + Tā marbūṭa</td><td><span class="aljamiado-naskh ar">دة</span></td><td class="nastaliq-col"><span class="aljamiado-nastaliq ar">دة</span></td><td><code>[da]</code></td></tr>
    <tr><td><strong>د</strong> (Dāl)</td><td>Isolada</td><td>do</td><td><span class="aljamiado-naskh ar">د</span> + <span class="aljamiado-naskh ar">و</span></td><td>Dāl isolada (<span class="aljamiado-naskh ar">د</span>) + Waw</td><td><span class="aljamiado-naskh ar">دو</span></td><td class="nastaliq-col"><span class="aljamiado-nastaliq ar">دو</span></td><td><code>[du]</code></td></tr>
    <tr><td><strong>د</strong> (Dāl)</td><td>Final</td><td>vida</td><td><span class="aljamiado-naskh ar">و</span> + <span class="aljamiado-naskh ar">ی</span> + <span class="aljamiado-naskh ar">د</span> + <span class="aljamiado-naskh ar">ة</span></td><td>Waw + Ye + Dāl final (<span class="aljamiado-naskh ar">ـد</span>) + Tā marbūṭa</td><td><span class="aljamiado-naskh ar">ویدة</span></td><td class="nastaliq-col"><span class="aljamiado-nastaliq ar">ویدة</span></td><td><code>[ˈvidɐ]</code></td></tr>
    <tr><td><strong>ر</strong> (Rā)</td><td>Isolada</td><td>rio</td><td><span class="aljamiado-naskh ar">ر</span> + <span class="aljamiado-naskh ar">ی</span> + <span class="aljamiado-naskh ar">و</span></td><td>Rā isolada (<span class="aljamiado-naskh ar">ر</span>) + Ye + Waw</td><td><span class="aljamiado-naskh ar">ریو</span></td><td class="nastaliq-col"><span class="aljamiado-nastaliq ar">ریو</span></td><td><code>[ˈhiu]</code></td></tr>
    <tr><td><strong>ر</strong> (Rā)</td><td>Isolada</td><td>ver</td><td><span class="aljamiado-naskh ar">و</span> + <span class="aljamiado-naskh ar">ر</span></td><td>Waw + Rā isolada (<span class="aljamiado-naskh ar">ر</span>)</td><td><span class="aljamiado-naskh ar">ور</span></td><td class="nastaliq-col"><span class="aljamiado-nastaliq ar">ور</span></td><td><code>[veɾ]</code></td></tr>
    <tr><td><strong>ز</strong> (Zāy)</td><td>Isolada</td><td>zero</td><td><span class="aljamiado-naskh ar">ز</span> + <span class="aljamiado-naskh ar">ر</span> + <span class="aljamiado-naskh ar">و</span></td><td>Zāy isolada (<span class="aljamiado-naskh ar">ز</span>) + Rā + Waw</td><td><span class="aljamiado-naskh ar">زرو</span></td><td class="nastaliq-col"><span class="aljamiado-nastaliq ar">زرو</span></td><td><code>[ˈzɛɾu]</code></td></tr>
    <tr><td><strong>ز</strong> (Zāy)</td><td>Final</td><td>paz</td><td><span class="aljamiado-naskh ar">پ</span> + <span class="aljamiado-naskh ar">ز</span></td><td>Pā + Zāy final (<span class="aljamiado-naskh ar">ـز</span>)</td><td><span class="aljamiado-naskh ar">پز</span></td><td class="nastaliq-col"><span class="aljamiado-nastaliq ar">پز</span></td><td><code>[pas]</code></td></tr>
    <tr><td><strong>ژ</strong> (Žā)</td><td>Isolada</td><td>já</td><td><span class="aljamiado-naskh ar">ژ</span> + <span class="aljamiado-naskh ar">ا</span></td><td>Žā isolada (<span class="aljamiado-naskh ar">ژ</span>) + Alif</td><td><span class="aljamiado-naskh ar">ژا</span></td><td class="nastaliq-col"><span class="aljamiado-nastaliq ar">ژا</span></td><td><code>[ʒa]</code></td></tr>
    <tr><td><strong>ژ</strong> (Žā)</td><td>Final</td><td>hoje</td><td><span class="aljamiado-naskh ar">ه</span> + <span class="aljamiado-naskh ar">ژ</span> + <span class="aljamiado-naskh ar">ه</span></td><td>He + Žā final (<span class="aljamiado-naskh ar">ـژ</span>) + He</td><td><span class="aljamiado-naskh ar">هژه</span></td><td class="nastaliq-col"><span class="aljamiado-nastaliq ar">هژه</span></td><td><code>[ˈoʒi]</code></td></tr>
    <tr><td><strong>و</strong> (Waw)</td><td>Isolada</td><td>o</td><td><span class="aljamiado-naskh ar">و</span></td><td>Waw isolada (<span class="aljamiado-naskh ar">و</span>)</td><td><span class="aljamiado-naskh ar">و</span></td><td class="nastaliq-col"><span class="aljamiado-nastaliq ar">و</span></td><td><code>[u]</code></td></tr>
    <tr><td><strong>و</strong> (Waw)</td><td>Final</td><td>livro</td><td><span class="aljamiado-naskh ar">ل</span> + <span class="aljamiado-naskh ar">ی</span> + <span class="aljamiado-naskh ar">و</span> + <span class="aljamiado-naskh ar">ر</span> + <span class="aljamiado-naskh ar">و</span></td><td>Lām + Ye + Waw final (<span class="aljamiado-naskh ar">ـو</span>) + Rā + Waw</td><td><span class="aljamiado-naskh ar">لیورو</span></td><td class="nastaliq-col"><span class="aljamiado-nastaliq ar">لیورو</span></td><td><code>[ˈlivɾu]</code></td></tr>
  </tbody>
</table>
</div>
#+END_EXPORT


# Lição 2: A Família do Bā (ب, پ, ت) e as 4 Posições Gráficas

A **Família do Bā** é composta por dentes rasos com uma bacia inferior. O corpo da letra é idêntico; o que muda é a **posição e quantidade de pontos**:
- **Bā (`ب`)**: 1 ponto em baixo. Som de *b*.
- **Pā (`پ`)**: 3 pontos em baixo. Som de *p*.
- **Tā (`ت`)**: 2 pontos em cima. Som de *t*.

**As 4 Posições da Família do Bā:**
- **Isolada**: `ب` / `پ` / `ت` (bacia completa)
- **Inicial**: `بـ` / `پـ` / `تـ` (dente inicial + braço à esquerda)
- **Medial**: `ـبـ` / `ـپـ` / `ـتـ` (dente medial conectado a ambos os lados)
- **Final**: `ـب` / `ـپ` / `ـت` (bacia final conectada à direita)

**Formas de ligação nos exemplos:**

#+BEGIN_EXPORT html
<div class="course-table-wrapper">
<table class="course-table">
  <thead>
    <tr>
      <th>Letra</th>
      <th>Forma Posicional</th>
      <th>Português</th>
      <th>Letras Desconstruídas</th>
      <th>Forma Específica Aplicada</th>
      <th>Palavra Costurada (<span class="base-font-name">Naskh</span>)</th>
      <th class="nastaliq-col">Palavra Costurada (Nastaliq)</th>
    </tr>
  </thead>
  <tbody>
    <tr><td><strong>ب</strong> (Bā)</td><td>Final</td><td>sob</td><td><span class="aljamiado-naskh ar">س</span> + <span class="aljamiado-naskh ar">ب</span></td><td>Sīn + Bā final (<span class="aljamiado-naskh ar">ـب</span>)</td><td><span class="aljamiado-naskh ar">سب</span></td><td class="nastaliq-col"><span class="aljamiado-nastaliq ar">سب</span></td></tr>
    <tr><td><strong>ب</strong> (Bā)</td><td>Inicial</td><td>boa</td><td><span class="aljamiado-naskh ar">ب</span> + <span class="aljamiado-naskh ar">و</span> + <span class="aljamiado-naskh ar">ة</span></td><td>Bā inicial (<span class="aljamiado-naskh ar">بـ</span>) + Waw + Tā marbūṭa</td><td><span class="aljamiado-naskh ar">بوة</span></td><td class="nastaliq-col"><span class="aljamiado-nastaliq ar">بوة</span></td></tr>
    <tr><td><strong>ب</strong> (Bā)</td><td>Medial</td><td>sabedoria</td><td><span class="aljamiado-naskh ar">س</span> + <span class="aljamiado-naskh ar">ب</span> + <span class="aljamiado-naskh ar">د</span> + <span class="aljamiado-naskh ar">ر</span> + <span class="aljamiado-naskh ar">ی</span> + <span class="aljamiado-naskh ar">ة</span></td><td>Sīn + Bā medial (<span class="aljamiado-naskh ar">ـبـ</span>) + Dāl + Rā + Ye + Tā marbūṭa</td><td><span class="aljamiado-naskh ar">سبدریة</span></td><td class="nastaliq-col"><span class="aljamiado-nastaliq ar">سبدریة</span></td></tr>

    <tr><td><strong>پ</strong> (Pā)</td><td>Isolada</td><td>zap</td><td><span class="aljamiado-naskh ar">ز</span> + <span class="aljamiado-naskh ar">ا</span> + <span class="aljamiado-naskh ar">پ</span></td><td>Zāy + Alif + Pā isolada (<span class="aljamiado-naskh ar">پ</span>)</td><td><span class="aljamiado-naskh ar">زاپ</span></td><td class="nastaliq-col"><span class="aljamiado-nastaliq ar">زاپ</span></td></tr>
    <tr><td><strong>پ</strong> (Pā)</td><td>Inicial</td><td>para</td><td><span class="aljamiado-naskh ar">پ</span> + <span class="aljamiado-naskh ar">ر</span> + <span class="aljamiado-naskh ar">ة</span></td><td>Pā inicial (<span class="aljamiado-naskh ar">پـ</span>) + Rā + Tā marbūṭa</td><td><span class="aljamiado-naskh ar">پرة</span></td><td class="nastaliq-col"><span class="aljamiado-nastaliq ar">پرة</span></td></tr>
    <tr><td><strong>پ</strong> (Pā)</td><td>Medial</td><td>esperança</td><td><span class="aljamiado-naskh ar">ا</span> + <span class="aljamiado-naskh ar">س</span> + <span class="aljamiado-naskh ar">پ</span> + <span class="aljamiado-naskh ar">ر</span> + <span class="aljamiado-naskh ar">ن</span> + <span class="aljamiado-naskh ar">چ</span> + <span class="aljamiado-naskh ar">ة</span></td><td>Alif + Sīn + Pā medial (<span class="aljamiado-naskh ar">ـپـ</span>) + Rā + Nūn + Chā + Tā marbūṭa</td><td><span class="aljamiado-naskh ar">اسپرنچة</span></td><td class="nastaliq-col"><span class="aljamiado-nastaliq ar">اسپرنچة</span></td></tr>

    <tr><td><strong>ت</strong> (Tā)</td><td>Inicial</td><td>tu / tudo</td><td><span class="aljamiado-naskh ar">ت</span> + <span class="aljamiado-naskh ar">و</span> / <span class="aljamiado-naskh ar">ت</span> + <span class="aljamiado-naskh ar">و</span> + <span class="aljamiado-naskh ar">د</span> + <span class="aljamiado-naskh ar">و</span></td><td>Tā inicial (<span class="aljamiado-naskh ar">تـ</span>) + Waw / Tā inicial (<span class="aljamiado-naskh ar">تـ</span>) + Waw + Dāl + Waw</td><td><span class="aljamiado-naskh ar">تو</span> / <span class="aljamiado-naskh ar">تودو</span></td><td class="nastaliq-col"><span class="aljamiado-nastaliq ar">تو</span> / <span class="aljamiado-naskh ar">تودو</span></td></tr>
    <tr><td><strong>ت</strong> (Tā)</td><td>Inicial</td><td>fruto</td><td><span class="aljamiado-naskh ar">ف</span> + <span class="aljamiado-naskh ar">ر</span> + <span class="aljamiado-naskh ar">و</span> + <span class="aljamiado-naskh ar">ت</span> + <span class="aljamiado-naskh ar">و</span></td><td>Fā + Rā + Waw + Tā inicial (<span class="aljamiado-naskh ar">تـ</span>) + Waw</td><td><span class="aljamiado-naskh ar">فروتو</span></td><td class="nastaliq-col"><span class="aljamiado-nastaliq ar">فروتو</span></td></tr>
    <tr><td><strong>ت</strong> (Tā)</td><td>Inicial</td><td>até</td><td><span class="aljamiado-naskh ar">ا</span> + <span class="aljamiado-naskh ar">ت</span> + <span class="aljamiado-naskh ar">ی</span></td><td>Alif + Tā inicial (<span class="aljamiado-naskh ar">تـ</span>) + Ye</td><td><span class="aljamiado-naskh ar">اتی</span></td><td class="nastaliq-col"><span class="aljamiado-nastaliq ar">اتی</span></td></tr>
  </tbody>
</table>
</div>
#+END_EXPORT


# Lição 3: As Famílias do Jīm (ج, چ) e do Sīn (س, ش)

Agora exploramos duas famílias de cauda semicircular que perdem a barriga ao se conectarem:
1. **Família do Jīm**: Cauda em semicírculo com cabeça angular.
   - **Jīm (`ج`)**: 1 ponto no centro/baixo. Som de *g brando* (*gente* `جنته`).
   - **Chā (`چ`)**: 3 pontos no centro/baixo. Representa o *c* brando, inclusive *ç* (*cidade* `چدده`, *você* `وچه`).
2. **Família do Sīn**: Três dentes serrilhados.
   - **Sīn (`س`)**: Sem pontos. Som de *s* surdo (*sua* `سوة`).
   - **Šīn (`ش`)**: 3 pontos em cima. Som de *ch/x* (*chave* `شوه`, *lixo* `لیشو`).

**Formas de ligação nos exemplos:**

#+BEGIN_EXPORT html
<div class="course-table-wrapper">
<table class="course-table">
  <thead>
    <tr>
      <th>Letra</th>
      <th>Forma Posicional</th>
      <th>Português</th>
      <th>Fórmula de Costura (Direita &rarr; Esquerda)</th>
      <th>Palavra Costurada (<span class="base-font-name">Naskh</span>)</th>
      <th class="nastaliq-col">Palavra Costurada (Nastaliq)</th>
    </tr>
  </thead>
  <tbody>
    <tr><td><strong>ج</strong> (Jīm)</td><td>Inicial</td><td>gente</td><td>Jīm inicial (<span class="aljamiado-naskh ar">جـ</span>) + Nūn + Tā + He</td><td><span class="aljamiado-naskh ar">جنته</span></td><td class="nastaliq-col"><span class="aljamiado-nastaliq ar">جنته</span></td></tr>
    <tr><td><strong>ج</strong> (Jīm)</td><td>Inicial</td><td>generosidade</td><td>Jīm inicial (<span class="aljamiado-naskh ar">جـ</span>) + Nūn + Rā + Zāy + Dāl + Dāl + He</td><td><span class="aljamiado-naskh ar">جنرزدده</span></td><td class="nastaliq-col"><span class="aljamiado-nastaliq ar">جنرزدده</span></td></tr>
    <tr><td><strong>ج</strong> (Jīm)</td><td>Inicial</td><td>gem</td><td>Jīm inicial (<span class="aljamiado-naskh ar">جـ</span>) + Mīm</td><td><span class="aljamiado-naskh ar">جم</span></td><td class="nastaliq-col"><span class="aljamiado-nastaliq ar">جم</span></td></tr>
    <tr><td><strong>چ</strong> (Chā)</td><td>Inicial</td><td>cidade</td><td>Chā inicial (<span class="aljamiado-naskh ar">چـ</span>) + Dāl + Dāl + He</td><td><span class="aljamiado-naskh ar">چدده</span></td><td class="nastaliq-col"><span class="aljamiado-nastaliq ar">چدده</span></td></tr>
    <tr><td><strong>چ</strong> (Chā)</td><td>Inicial</td><td>você</td><td>Waw + Chā inicial (<span class="aljamiado-naskh ar">چـ</span>) + He</td><td><span class="aljamiado-naskh ar">وچه</span></td><td class="nastaliq-col"><span class="aljamiado-nastaliq ar">وچه</span></td></tr>
    <tr><td><strong>چ</strong> (Chā)</td><td>Medial</td><td>fixo</td><td>Fā + Ye + Chā medial (<span class="aljamiado-naskh ar">ـچـ</span>) + Waw</td><td><span class="aljamiado-naskh ar">فیچو</span></td><td class="nastaliq-col"><span class="aljamiado-nastaliq ar">فیچو</span></td></tr>
    <tr><td><strong>س</strong> (Sīn)</td><td>Inicial</td><td>sua</td><td>Sīn inicial (<span class="aljamiado-naskh ar">سـ</span>) + Waw + Tā marbūṭa</td><td><span class="aljamiado-naskh ar">سوة</span></td><td class="nastaliq-col"><span class="aljamiado-nastaliq ar">سوة</span></td></tr>
    <tr><td><strong>س</strong> (Sīn)</td><td>Medial</td><td>processo</td><td>Pā + Rā + Chā + Sīn medial (<span class="aljamiado-naskh ar">ـسـ</span>) + Waw</td><td><span class="aljamiado-naskh ar">پرچسو</span></td><td class="nastaliq-col"><span class="aljamiado-nastaliq ar">پرچسو</span></td></tr>
    <tr><td><strong>س</strong> (Sīn)</td><td>Final</td><td>mas</td><td>Mīm + Sīn final (<span class="aljamiado-naskh ar">ـس</span>)</td><td><span class="aljamiado-naskh ar">مس</span></td><td class="nastaliq-col"><span class="aljamiado-nastaliq ar">مس</span></td></tr>
    <tr><td><strong>ش</strong> (Šīn)</td><td>Inicial</td><td>chave</td><td>Šīn inicial (<span class="aljamiado-naskh ar">شـ</span>) + Waw + He</td><td><span class="aljamiado-naskh ar">شوه</span></td><td class="nastaliq-col"><span class="aljamiado-nastaliq ar">شوه</span></td></tr>
    <tr><td><strong>ش</strong> (Šīn)</td><td>Medial</td><td>lixo</td><td>Lām + Ye + Šīn medial (<span class="aljamiado-naskh ar">ـشـ</span>) + Waw</td><td><span class="aljamiado-naskh ar">لیشو</span></td><td class="nastaliq-col"><span class="aljamiado-nastaliq ar">لیشو</span></td></tr>
    <tr><td><strong>ش</strong> (Šīn)</td><td>Isolada</td><td>flash</td><td>Fā + Lām + Alif + Šīn isolada (<span class="aljamiado-naskh ar">ش</span>)</td><td><span class="aljamiado-naskh ar">فلاش</span></td><td class="nastaliq-col"><span class="aljamiado-nastaliq ar">فلاش</span></td></tr>
  </tbody>
</table>
</div>
#+END_EXPORT


# Lição 4: As Letras de Alça e Gancho (ف, ك, غ, ل)

Nesta lição estudamos as letras com hastes elevadas e laços ovais:
- **Fā (`ف`)**: Cabeça oval com 1 ponto em cima. Som de *f*.
- **Kāf (`ك`)**: Traço com curvatura. Som de *k/c/q*.
- **Ghayn (`غ`)**: Tem a forma de ʿayn (ع) com um ponto acima. Representa o /ɡ/ de *água* (`آغوة`). A variante com gāf (`گ`) também é válida: `آگوة`.
- **Lām (`ل`)**: Haste vertical alta com bacia descendente. Som de *l*.

**Formas de ligação nos exemplos:**

#+BEGIN_EXPORT html
<div class="course-table-wrapper">
<table class="course-table">
  <thead>
    <tr>
      <th>Letra</th>
      <th>Forma Posicional</th>
      <th>Português</th>
      <th>Fórmula de Costura (Direita &rarr; Esquerda)</th>
      <th>Palavra Costurada (<span class="base-font-name">Naskh</span>)</th>
      <th class="nastaliq-col">Palavra Costurada (Nastaliq)</th>
    </tr>
  </thead>
  <tbody>
    <tr><td><strong>ف</strong> (Fā)</td><td>Inicial</td><td>faz</td><td>Fā inicial (<span class="aljamiado-naskh ar">فـ</span>) + Zāy</td><td><span class="aljamiado-naskh ar">فز</span></td><td class="nastaliq-col"><span class="aljamiado-nastaliq ar">فز</span></td></tr>
    <tr><td><strong>ف</strong> (Fā)</td><td>Inicial</td><td>professora</td><td>Pā + Rā + Fā inicial (<span class="aljamiado-naskh ar">فـ</span>) + Sīn + Rā + Tā marbūṭa</td><td><span class="aljamiado-naskh ar">پرفسرة</span></td><td class="nastaliq-col"><span class="aljamiado-nastaliq ar">پرفسرة</span></td></tr>
    <tr><td><strong>ف</strong> (Fā)</td><td>Isolada</td><td>off</td><td>Alif + Fā isolada (<span class="aljamiado-naskh ar">ف</span>)</td><td><span class="aljamiado-naskh ar">اف</span></td><td class="nastaliq-col"><span class="aljamiado-nastaliq ar">اف</span></td></tr>
    <tr><td><strong>ك</strong> (Kāf)</td><td>Inicial</td><td>cada</td><td>Kāf inicial (<span class="aljamiado-naskh ar">كـ</span>) + Dāl + Tā marbūṭa</td><td><span class="aljamiado-naskh ar">كدة</span></td><td class="nastaliq-col"><span class="aljamiado-nastaliq ar">كدة</span></td></tr>
    <tr><td><strong>ك</strong> (Kāf)</td><td>Medial</td><td>busca</td><td>Bā + Waw + Sīn + Kāf medial (<span class="aljamiado-naskh ar">ـكـ</span>) + Tā marbūṭa</td><td><span class="aljamiado-naskh ar">بوسكة</span></td><td class="nastaliq-col"><span class="aljamiado-nastaliq ar">بوسكة</span></td></tr>
    <tr><td><strong>ك</strong> (Kāf)</td><td>Final</td><td>check</td><td>Chā + Kāf final (<span class="aljamiado-naskh ar">ـك</span>)</td><td><span class="aljamiado-naskh ar">چك</span></td><td class="nastaliq-col"><span class="aljamiado-nastaliq ar">چك</span></td></tr>
    <tr><td><strong>غ</strong> (Ghayn)</td><td>Inicial</td><td>guia</td><td>Ghayn inicial (<span class="aljamiado-naskh ar">غـ</span>) + Ye + Tā marbūṭa</td><td><span class="aljamiado-naskh ar">غیة</span></td><td class="nastaliq-col"><span class="aljamiado-nastaliq ar">غیة</span></td></tr>
    <tr><td><strong>غ</strong> (Ghayn)</td><td>Inicial</td><td>água</td><td>Alif com madd + Ghayn inicial (<span class="aljamiado-naskh ar">غـ</span>) + Waw + Tā marbūṭa</td><td><span class="aljamiado-naskh ar">آغوة</span></td><td class="nastaliq-col"><span class="aljamiado-nastaliq ar">آغوة</span></td></tr>
    <tr><td><strong>غ</strong> (Ghayn)</td><td>Final</td><td>blog</td><td>Bā + Lām + Ghayn final (<span class="aljamiado-naskh ar">ـغ</span>)</td><td><span class="aljamiado-naskh ar">بلغ</span></td><td class="nastaliq-col"><span class="aljamiado-nastaliq ar">بلغ</span></td></tr>
    <tr><td><strong>ل</strong> (Lām)</td><td>Inicial</td><td>luz</td><td>Lām inicial (<span class="aljamiado-naskh ar">لـ</span>) + Waw + Zāy</td><td><span class="aljamiado-naskh ar">لوز</span></td><td class="nastaliq-col"><span class="aljamiado-nastaliq ar">لوز</span></td></tr>
    <tr><td><strong>ل</strong> (Lām)</td><td>Medial</td><td>pelo</td><td>Pā + Lām medial (<span class="aljamiado-naskh ar">ـلـ</span>) + Waw</td><td><span class="aljamiado-naskh ar">پلو</span></td><td class="nastaliq-col"><span class="aljamiado-nastaliq ar">پلو</span></td></tr>
    <tr><td><strong>ل</strong> (Lām)</td><td>Final</td><td>sol</td><td>Sīn + Lām final (<span class="aljamiado-naskh ar">ـل</span>)</td><td><span class="aljamiado-naskh ar">سل</span></td><td class="nastaliq-col"><span class="aljamiado-nastaliq ar">سل</span></td></tr>
  </tbody>
</table>
</div>
#+END_EXPORT


# Lição 5: Laços Circulares e Nasais (م, ن, ی)

Nesta lição cobrimos as letras com laço circular e a semivogal flexível:
- **Mīm (`م`)**: Laço redondo com cauda descendente. Som de *m*, marcador padrão de todas as vogais nasais finais (*bom* `بم`, *-ão* `اوم`) e nasalização antes de *p/b* (*campo* `كمپو`).
- **Nūn (`ن`)**: Bacia com 1 ponto superior. Som de *n* e nasalização interior antes das demais consoantes (*gente* `جنته`).
- **Ye (`ی`)**: Curva em forma de cisne/S. Som de *i*, *e* tónico e semivogal.

**Formas de ligação nos exemplos:**

#+BEGIN_EXPORT html
<div class="course-table-wrapper">
<table class="course-table">
  <thead>
    <tr>
      <th>Letra</th>
      <th>Forma Posicional</th>
      <th>Português</th>
      <th>Fórmula de Costura (Direita &rarr; Esquerda)</th>
      <th>Palavra Costurada (<span class="base-font-name">Naskh</span>)</th>
      <th class="nastaliq-col">Palavra Costurada (Nastaliq)</th>
    </tr>
  </thead>
  <tbody>
    <tr><td><strong>م</strong> (Mīm)</td><td>Inicial</td><td>muito</td><td>Mīm inicial (<span class="aljamiado-naskh ar">مـ</span>) + Waw + Ye + Tā + Waw</td><td><span class="aljamiado-naskh ar">مویتو</span></td><td class="nastaliq-col"><span class="aljamiado-nastaliq ar">مویتو</span></td></tr>
    <tr><td><strong>م</strong> (Mīm)</td><td>Medial</td><td>como</td><td>Kāf + Mīm medial (<span class="aljamiado-naskh ar">ـمـ</span>) + Waw</td><td><span class="aljamiado-naskh ar">كمو</span></td><td class="nastaliq-col"><span class="aljamiado-nastaliq ar">كمو</span></td></tr>
    <tr><td><strong>م</strong> (Mīm)</td><td>Final</td><td>bom</td><td>Bā + Mīm final (<span class="aljamiado-naskh ar">ـم</span>)</td><td><span class="aljamiado-naskh ar">بم</span></td><td class="nastaliq-col"><span class="aljamiado-nastaliq ar">بم</span></td></tr>
    <tr><td><strong>ن</strong> (Nūn)</td><td>Inicial</td><td>não</td><td>Nūn inicial (<span class="aljamiado-naskh ar">نـ</span>) + Alif + Waw + Mīm</td><td><span class="aljamiado-naskh ar">ناوم</span></td><td class="nastaliq-col"><span class="aljamiado-nastaliq ar">ناوم</span></td></tr>
    <tr><td><strong>ن</strong> (Nūn)</td><td>Inicial</td><td>análise</td><td>Alif + Nūn inicial (<span class="aljamiado-naskh ar">نـ</span>) + Alif + Lām + Ye + Zāy + He</td><td><span class="aljamiado-naskh ar">انالیزه</span></td><td class="nastaliq-col"><span class="aljamiado-nastaliq ar">انالیزه</span></td></tr>
    <tr><td><strong>ن</strong> (Nūn)</td><td>Isolada</td><td>on</td><td>Alif + Nūn isolada (<span class="aljamiado-naskh ar">ن</span>)</td><td><span class="aljamiado-naskh ar">ان</span></td><td class="nastaliq-col"><span class="aljamiado-nastaliq ar">ان</span></td></tr>
    <tr><td><strong>ی</strong> (Ye)</td><td>Inicial</td><td>ilumina</td><td>Ye inicial (<span class="aljamiado-naskh ar">یـ</span>) + Lām + Waw + Mīm + Nūn + Tā marbūṭa</td><td><span class="aljamiado-naskh ar">یلومنة</span></td><td class="nastaliq-col"><span class="aljamiado-nastaliq ar">یلومنة</span></td></tr>
    <tr><td><strong>ی</strong> (Ye)</td><td>Medial (primeiro Ye)</td><td>minha</td><td>Mīm + Ye medial (<span class="aljamiado-naskh ar">ـیـ</span>) + Nūn + Ye + Tā marbūṭa</td><td><span class="aljamiado-naskh ar">مینیة</span></td><td class="nastaliq-col"><span class="aljamiado-nastaliq ar">مینیة</span></td></tr>
    <tr><td><strong>ی</strong> (Ye)</td><td>Final</td><td>até</td><td>Alif + Tā + Ye final (<span class="aljamiado-naskh ar">ـی</span>)</td><td><span class="aljamiado-naskh ar">اتی</span></td><td class="nastaliq-col"><span class="aljamiado-nastaliq ar">اتی</span></td></tr>
  </tbody>
</table>
</div>
#+END_EXPORT


# Lição 6: O Universo do He (ه) e Suas Complexidades Ortográficas

Observe a posição de He nos exemplos e compare as terminações de vogal e de plural.

### He, vogais finais e plural

1. **Forma Posicional Isolada e Inicial $\rightarrow$ H Mudo Latino**:
   - Quando aparece no início da palavra, **He (`ه`)** representa o *H mudo latino* da raiz etimológica.
   - Exemplo 1: *homem* $\rightarrow$ `ه` (inicial) + `م` + `م` $\rightarrow$ **`همم`**
   - Exemplo 2: *honra* $\rightarrow$ `ه` (inicial) + `ن` + `ر` + `ة` $\rightarrow$ **`هنرة`**
   - Exemplo 3: *hoje* $\rightarrow$ `ه` (inicial) + `ژ` + `ه` $\rightarrow$ **`هژه`**

2. **He no interior da palavra $\rightarrow$ RR Duplo Intervocálico**:
   - Em posição intervocálica interna, o **He (`ه` / `ـهـ`)** marca a fricativa forte /RR/ de *carro* e *terra*.
   - Exemplo 1: *carro* $\rightarrow$ `ك` + `ا` + `ه` (forma inicial após Alif) + `و` $\rightarrow$ **`كاهو`** (contrapondo a *caro* `كرو` com Rā)
   - Exemplo 2: *terra* $\rightarrow$ `ت` + `ه` (medial RR) + `ة` (tā marbūṭa final *-a*) $\rightarrow$ **`تهة`**

3. **Terminação da palavra $\rightarrow$ Tā marbūṭa e He para Vogais Atónicas Finais (-a, -e)**:
   - A tā marbūṭa (ة) marca o -a final átono: boa بوة, casa كزة. Escreva de como ده e da como دة. A conjunção e escreve-se ه e o verbo é escreve-se اه. Para o -e átono, use somente ه.
   - Exemplo 1: *boa* $\rightarrow$ `ب` + `و` + `ة` $\rightarrow$ **`بوة`**
   - Exemplo 2: *que* $\rightarrow$ `ك` + `ه` $\rightarrow$ **`كه`**
   - Exemplo 3: *para* $\rightarrow$ `پ` + `ر` + `ة` $\rightarrow$ **`پرة`**

4. **Marca do Plural Nominal $\rightarrow$ sīn (`ـس`)**:
   - O plural nominal escreve-se por padrão com sīn (س), como em livros لیوروس e homens همنس. O sufixo -hā (ـها) é uma opção de escrita para o mesmo plural, como em لیوروها.
   - Exemplo: *livros* $\rightarrow$ `لیورو` (*livro*) + `ـس` (*sīn*) $\rightarrow$ **`لیوروس`**

5. **Contraste R- Inicial vs. H- Mudo (Rā `ر` vs. He `ه`)**:
   - O R inicial forte é grafado **estritamente com Rā (`ر`)** (*rio* `ریو`, *rua* `روة`), usando **He (`ه`)** para o H mudo inicial (*honra* `هنرة`, *homem* `همم`).

**Desconstrução Posicional e Funcional do He:**

#+BEGIN_EXPORT html
<div class="course-table-wrapper">
<table class="course-table">
  <thead>
    <tr>
      <th>Função Ortográfica do He</th>
      <th>Forma Gráfica</th>
      <th>Português</th>
      <th>Letras Desconstruídas</th>
      <th>Palavra Costurada (<span class="base-font-name">Naskh</span>)</th>
      <th class="nastaliq-col">Palavra Costurada (Nastaliq)</th>
    </tr>
  </thead>
  <tbody>
    <tr><td>1. H Mudo Inicial</td><td>Inicial (<span class="aljamiado-naskh ar">هـ</span>)</td><td>honra</td><td><span class="aljamiado-naskh ar">ه</span> + <span class="aljamiado-naskh ar">ن</span> + <span class="aljamiado-naskh ar">ر</span> + <span class="aljamiado-naskh ar">ة</span></td><td><span class="aljamiado-naskh ar">هنرة</span></td><td class="nastaliq-col"><span class="aljamiado-nastaliq ar">هنرة</span></td></tr>
    <tr><td>1. H Mudo Inicial</td><td>Inicial (<span class="aljamiado-naskh ar">هـ</span>)</td><td>homem</td><td><span class="aljamiado-naskh ar">ه</span> + <span class="aljamiado-naskh ar">م</span> + <span class="aljamiado-naskh ar">م</span></td><td><span class="aljamiado-naskh ar">همم</span></td><td class="nastaliq-col"><span class="aljamiado-nastaliq ar">همم</span></td></tr>
    <tr><td>2. RR Intervocálico</td><td>Inicial após Alif (<span class="aljamiado-naskh ar">هـ</span>)</td><td>carro</td><td><span class="aljamiado-naskh ar">ك</span> + <span class="aljamiado-naskh ar">ا</span> + <span class="aljamiado-naskh ar">ه</span> + <span class="aljamiado-naskh ar">و</span></td><td><span class="aljamiado-naskh ar">كاهو</span></td><td class="nastaliq-col"><span class="aljamiado-nastaliq ar">كاهو</span></td></tr>
    <tr><td>2. RR Intervocálico</td><td>Medial (<span class="aljamiado-naskh ar">ـهـ</span>)</td><td>terra</td><td><span class="aljamiado-naskh ar">ت</span> + <span class="aljamiado-naskh ar">ه</span> + <span class="aljamiado-naskh ar">ة</span></td><td><span class="aljamiado-naskh ar">تهة</span></td><td class="nastaliq-col"><span class="aljamiado-nastaliq ar">تهة</span></td></tr>
    <tr><td>3. Vogal final -a</td><td>Final (<span class="aljamiado-naskh ar">ة</span> / <span class="aljamiado-naskh ar">ـة</span>)</td><td>boa</td><td><span class="aljamiado-naskh ar">ب</span> + <span class="aljamiado-naskh ar">و</span> + <span class="aljamiado-naskh ar">ة</span></td><td><span class="aljamiado-naskh ar">بوة</span></td><td class="nastaliq-col"><span class="aljamiado-nastaliq ar">بوة</span></td></tr>
    <tr><td>4. Plural Nominal sīn</td><td>Sufixo (<span class="aljamiado-naskh ar">ـس</span>)</td><td>livros</td><td><span class="aljamiado-naskh ar">ل</span> + <span class="aljamiado-naskh ar">ی</span> + <span class="aljamiado-naskh ar">و</span> + <span class="aljamiado-naskh ar">ر</span> + <span class="aljamiado-naskh ar">و</span> + <span class="aljamiado-naskh ar">س</span></td><td><span class="aljamiado-naskh ar">لیوروس</span></td><td class="nastaliq-col"><span class="aljamiado-nastaliq ar">لیوروس</span></td></tr>
    <tr><td>5. Contraste R- (Rā)</td><td>Rā Inicial (<span class="aljamiado-naskh ar">ر</span>)</td><td>rio</td><td><span class="aljamiado-naskh ar">ر</span> + <span class="aljamiado-naskh ar">ی</span> + <span class="aljamiado-naskh ar">و</span></td><td><span class="aljamiado-naskh ar">ریو</span></td><td class="nastaliq-col"><span class="aljamiado-nastaliq ar">ریو</span></td></tr>
  </tbody>
</table>
</div>
#+END_EXPORT


# Lição 7: Síntese de Leitura e Costura de Frases

Chegamos à fase de **costura completa de frases**. Vamos montar três orações completas aplicando tudo o que aprendemos:

**Frase A**: *O homem sábio fala com humildade e paz.*
- **Desconstrução**: `و` (*O*) + `همم` (*homem*) + `سابیو` (*sábio*) + `فلة` (*fala*) + `كم` (*com*) + `اوملدده` (*humildade*) + `ه` (*e*) + `پز` (*paz*).
- **Costura Final**: `و همم سابیو فلة كم اوملدده ه پز.`

**Frase B**: *A verdadeira riqueza está na generosidade do coração.*
- **Desconstrução**: `ا` (*A*) + `ورددیرة` (*verdadeira*) + `ریكزة` (*riqueza*) + `استا` (*está*) + `نة` (*na*) + `جنرزدده` (*generosidade*) + `دو` (*do*) + `كرچاو` (*coração*).
- **Costura Final**: `ا ورددیرة ریكزة استا نة جنرزدده دو كرچاو.`

**Frase C**: *Os rios correm para o mar e renovam as águas da terra.*
- **Desconstrução**: `وس` (*Os*) + `ریوس` (*rios*) + `كهم` (*correm*) + `پرة` (*para*) + `و` (*o*) + `مر` (*mar*) + `ه` (*e*) + `رنوم` (*renovam*) + `اس` (*as*) + `اغوس` (*águas*) + `دة` (*da*) + `تهة` (*terra*).
- **Costura Final**: `وس ریوس كهم پرة و مر ه رنوم اس اغوس دة تهة.`


# A Arte da Grafia Vocálica: Equilibrando Economia Ortográfica e Evitação de Ambiguidade

Após dominar a anatomia das letras e suas conexões, você se depara com o **verdadeiro desafio prático do Aljamiado**: desenvolver a intuição para decidir *quando explicitar uma vogal* e *quando economizá-la*.

A escrita perso-árabe é fundamentalmente **consonantal e cursiva**. Dominá-la no dia a dia significa saber calibrar continuamente uma balança entre dois princípios fundamentais:

**1. O Princípio da Economia Visual (Velocidade e Fluidez)**
- Escrever cada vogal atónica interna com letras explícitas tornaria o texto pesado, lento e visualmente poluído.
- Em português, o esqueleto consonantal das palavras mais frequentes é tão distinto que o leitor lusófono o reconhece instantaneamente.
- *Exemplo*: A preposição *para* é grafada ~پرة~ (Pā + Rā + Tā marbūṭa) e a conjunção *como* é grafada ~كمو~ (Kāf + Mīm + Waw), deixando implícita a vogal da primeira sílaba. Omitir esses traços desnecessários acelera a escrita fluida.

**2. A Evitação Deslizante de Ambiguidade (Clareza Semântica)**
- Sempre que a omissão de uma vogal puder criar confusão entre duas palavras com a mesma grafia ou dificultar a leitura de um termo raro, a grafia desliza em direção à **explicitação vocálica**.
- **Contrastes de leitura**:
  - *pó* (~پو~) vs. *pau* (~پاو~) — O Alif explicita o ditongo aberto ~au~.
  - *caro* (~كرو~ com Rā simples) vs. *carro* (~كاهو~ com He para RR).
- **Sílaba Tónica e Ditongos**: Vogais tónicas fortes e ditongos mantêm seus suportes matres lectionis (~ا~, ~و~, ~ی~) para marcar o pico de intensidade da palavra (*riqueza* ~ریكزة~, *vida* ~ویدة~).

**3. A Delicadeza do Tamanho da Palavra: Palavras Curtas vs. Palavras Longas**
Este é um dos aspectos mais elegantes da dinâmica do Aljamiado:
- **Palavras Curtas (Monossilábicas e Bissilábicas)**: Possuem pouca ancoragem consonantal. Por isso, **precisam com muito mais frequência de vogais desambiguadoras** para não colidirem visualmente com outros vocábulos (*pó* ~پو~, *pau* ~پاو~, *fé* ~فی~, *voz* ~وز~).
- **Palavras Longas (Polissilábicas)**: Em palavras mais longas, há mais consoantes para guiar a leitura. O contexto ajuda a decidir quais vogais podem ficar implícitas:
  - *sabedoria* $\rightarrow$ ~سبدریة~ (descarte total das vogais mediais *a* e *e*).
  - *generosidade* $\rightarrow$ ~جنرزدده~ (descarte de todas as vogais internas *e*, *o*, *i*).
  - *esperança* $\rightarrow$ ~اسپرنچة~ (descarte das vogais internas).

**A Escala Deslizante de Proficiência:**

#+BEGIN_EXPORT html
<div class="course-table-wrapper">
<table class="course-table">
  <thead>
    <tr>
      <th>Regime Ortográfico</th>
      <th>Objetivo Principal</th>
      <th>Exemplo (Português)</th>
      <th>Grafia no Aljamiado</th>
      <th>Justificativa da Balança</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>Didático / Explícito</strong></td>
      <td>Mostrar ao aprendiz como recuperar as vogais.</td>
      <td>coração</td>
      <td><span class="aljamiado-naskh ar">كرچاو</span></td>
      <td>Alif e Waw representam o ditongo nasal nesta variante (<i>-ão</i> &rarr; <span class="aljamiado-naskh ar">او</span>).</td>
    </tr>
    <tr>
      <td><strong>Econômico / Fluente</strong></td>
      <td>Maximizar a velocidade de escrita manual e a elegância visual em palavras longas.</td>
      <td>sabedoria / generosidade</td>
      <td><span class="aljamiado-naskh ar">سبدریة</span> / <span class="aljamiado-naskh ar">جنرزدده</span></td>
      <td>Omitem-se vogais recuperáveis pelo contexto. Em sabedoria, o Ye continua visível.</td>
    </tr>
    <tr>
      <td><strong>Desambiguador</strong></td>
      <td>Evitar colisão de significado em palavras curtas ou homógrafas.</td>
      <td>pau vs. pó</td>
      <td><span class="aljamiado-naskh ar">پاو</span> vs. <span class="aljamiado-naskh ar">پو</span></td>
      <td>Insere-se o Alif em palavras curtas para evitar colisões vocálicas.</td>
    </tr>
  </tbody>
</table>
</div>
#+END_EXPORT

Esta dinâmica entre **economia** e **clareza** é o segredo para ler e escrever Aljamiado com naturalidade. Para consultar as regras detalhadas de ditongos, numerais e logogramas, veja a [[file:index.org][Especificação Ortográfica Principal (index.org)]].


# O Sistema de Matres Lectionis para Encontros Vocálicos

Outra chave mestra para a leitura e escrita no Aljamiado Português é compreender como o alfabeto perso-árabe lida com as **cinco letras vocálicas da escrita portuguesa** (*a, e, i, o, u*).

Como o alfabeto não possui 5 letras de vogais isoladas equivalentes às latinas, ele utiliza o sistema tradicional de **Matres Lectionis** ("Mães de Leitura"): a grafia **atrai cada som vocálico para a vogal longa ou semivogal foneticamente mais próxima**.

**A Regra da Proximidade Fonética:**

1. **Alif (`ا` / `آ`) $\rightarrow$ A Família Central do [a]**:
   - Atrai o som do **A** tónico e atua como suporte de início de palavra (*a* `ا`, *já* `ژا`, *água* `آغوة`).
   - Nos ditongos abertos, une-se a Waw ou Ye para diferenciar o timbre (*pau* `پاو` vs. *pó* `پو`).

2. **Waw (`و`) $\rightarrow$ A Família Labial/Posterior ([o], [u], [w])**:
   - Atrai tanto o **O** quanto o **U**, além da semivogal [w].
   - *Encontros com Waw*: *ou* (`او`), *ao* (`او`), *pau* (`پاو`), *meu* (`میو`), *rio* (`ریو`).
   - Como o português aproxima foneticamente o *o* atónico final do *u* (`[u]`), ambos são representados naturalmente por **Waw (`و`)** (*livro* `لیورو`, *como* `كمو`, *tudo* `تودو`).

3. **Ye (`ی`) $\rightarrow$ A Família Palatal/Anterior ([e], [i], [j])**:
   - Atrai tanto o **E** tónico quanto o **I**, além da semivogal [j].
   - *Encontros com Ye*: *pai* (`پای`), *gostei* (`غوستی`), *lei* (`لی`), *raiz* (`رایز`).
   - As vogais tónicas elevadas utilizam **Ye** para marcar o pico silábico (*vida* `ویدة`, *riqueza* `ریكزة`).

4. **Tā marbūṭa e He $\rightarrow$ As Vogais Atónicas Finais Breves ([a], [i]/[e])**:
   - A tā marbūṭa (ة) marca o -a final átono: boa بوة, casa كزة. Escreva de como ده e da como دة. A conjunção e escreve-se ه e o verbo é escreve-se اه. Para o -e átono, use somente ه.

**Tabela de Mapeamento de Ditongos e Encontros Vocálicos:**

#+BEGIN_EXPORT html
<div class="course-table-wrapper">
<table class="course-table">
  <thead>
    <tr>
      <th>Encontro Vocálico / Ditongo</th>
      <th>Suportes Utilizados (Matres Lectionis)</th>
      <th>Exemplo em Português</th>
      <th>Grafia no Aljamiado</th>
      <th>Mapeamento Fonético</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>-au / -ao</strong></td>
      <td>Alif + Waw (<span class="aljamiado-naskh ar">او</span>)</td>
      <td>pau / ao / ou</td>
      <td><span class="aljamiado-naskh ar">پاو</span> / <span class="aljamiado-naskh ar">او</span></td>
      <td>Alif (central [a]) + Waw (posterior [w])</td>
    </tr>
    <tr>
      <td><strong>-ai / a-í</strong></td>
      <td>Alif + Ye (<span class="aljamiado-naskh ar">ای</span>)</td>
      <td>pai / raiz (hiato) / mais</td>
      <td><span class="aljamiado-naskh ar">پای</span> / <span class="aljamiado-naskh ar">رایز</span> / <span class="aljamiado-naskh ar">مایس</span></td>
      <td>Alif (central [a]) + Ye (palatal [j])</td>
    </tr>
    <tr>
      <td><strong>-ei / -é</strong></td>
      <td>Ye final (<span class="aljamiado-naskh ar">ـی</span> / <span class="aljamiado-naskh ar">ـی</span>)</td>
      <td>gostei / até / fé</td>
      <td><span class="aljamiado-naskh ar">غوستی</span> / <span class="aljamiado-naskh ar">اتی</span> / <span class="aljamiado-naskh ar">فی</span></td>
      <td>Ye (palatal [e]/[i]) atrai a terminação tónica</td>
    </tr>
    <tr>
      <td><strong>-eu / -io</strong></td>
      <td>Ye + Waw (<span class="aljamiado-naskh ar">یو</span>)</td>
      <td>meu / rio (hiato) / seu</td>
      <td><span class="aljamiado-naskh ar">میو</span> / <span class="aljamiado-naskh ar">ریو</span> / <span class="aljamiado-naskh ar">سیو</span></td>
      <td>Ye (anterior) + Waw (posterior [w])</td>
    </tr>
    <tr>
      <td><strong>-au (Oral)</strong></td>
      <td>Alif + Waw (<span class="aljamiado-naskh ar">او</span>)</td>
      <td>pau / mau / ao</td>
      <td><span class="aljamiado-naskh ar">پاو</span> / <span class="aljamiado-naskh ar">ماو</span> / <span class="aljamiado-naskh ar">او</span></td>
      <td>Alif (central [a]) + Waw (posterior [w])</td>
    </tr>
    <tr>
      <td><strong>-ão (Nasal Singular)</strong></td>
      <td>Alif + Waw + Mīm (<span class="aljamiado-naskh ar">اوم</span>)</td>
      <td>pão / mão / não / coração</td>
      <td><span class="aljamiado-naskh ar">پاوم</span> / <span class="aljamiado-naskh ar">ماوم</span> / <span class="aljamiado-naskh ar">ناوم</span> / <span class="aljamiado-naskh ar">كرچاوم</span></td>
      <td>AOM (Alif-Waw-Mīm): desambigua de -au (<i>pão</i> <span class="aljamiado-naskh ar">پاوم</span> vs <i>pau</i> <span class="aljamiado-naskh ar">پاو</span>)</td>
    </tr>
    <tr>
      <td><strong>-ões (Nasal Plural)</strong></td>
      <td>Waw + Mīm ou Waw + Ye, seguidos de sīn (<span class="aljamiado-naskh ar">ومس</span> / <span class="aljamiado-naskh ar">ویس</span>)</td>
      <td>razões / corações</td>
      <td><span class="aljamiado-naskh ar">رزومس</span> / <span class="aljamiado-naskh ar">كرچویس</span></td>
      <td>Ditongo nasal [õj̃s] com Mīm em razões e Ye em corações + marca de plural sīn</td>
    </tr>
  </tbody>
</table>
</div>
#+END_EXPORT

**O Paradigma Alternante: *-ço / -ção / -ções* (ـچو / ـچاوم / ـچومس) e *-são / -sões* (ـزاوم / ـزومس)**

Uma das alternâncias morfológicas de maior relevância prática no Aljamiado Português é o trio **-ço / -ção / -ções** (e a sua paralela **-são / -sões**):
- **Base em *-ço***: Grafado com Chā e Waw final: **`ـچو`** (*pedaço* ~پدچو~, *laço* ~لاچو~).
- **Singular em *-ção***: O ditongo nasal é grafado canonicamente com AOM: **`ـچاوم`** (*coração* ~كرچاوم~, *nação* ~نچاوم~, *opção* ~اپچاوم~). Na escrita taquigráfica ultra-econômica (Prioridade 4), admite-se a notação logogramática direta com Mīm: **`ـچم`** (*coração* ~كرچم~, *convenção* ~كنونچم~).
- **Plural em *-ções***: O ditongo nasal flexionado une a vocalização nasal à marca de plural nominal ~ـس~ (*sīn*): **`ـچومس`** / **`ـچویس`** (*corações* ~كرچویس~, *nações* ~نچومس~ / ~نچویس~). Em escrita taquigráfica: **`ـچمس`** (*convenções* ~كنونچمس~).
- **Série Paralela em *-são / -sões***: Segue exatamente a mesma regra com Zāy (`ز`) para o som sonoro [z] (*razão* ~رزاوم~ / ~رزم~ $\rightarrow$ *razões* ~رزومس~ / ~رزمس~; *visão* ~ویزاوم~ / ~ویزم~ $\rightarrow$ *visões* ~ویزومس~ / ~ویزمس~) e Sīn (`س`) para o som surdo [s] (*missão* ~مساوم~ / ~مسم~ $\rightarrow$ *missões* ~مسومس~ / ~مسمس~).

**Vogais Finais: -e átono em He (`ه`) e Suporte de Hamzah para Oxítonas (-í = `ـئ` / -ú = `ـؤ`)**
- **-e final átono**: Escreva He (`ه`), como em *gente* `جنته`, *se* `سه` e *une* `اونه`.
- **Oxítonas Finais em *-í* e *-ú* e Hiatos Tónicos**: Recomenda-se o suporte de **Hamzah sobre Ye ou Waw** (`ئ` / `ؤ`) como o ideal gráfico para desambiguação tónica (*aqui* ~اكئ~, *rubi* ~ربئ~, *caju* ~كژؤ~, *país* ~پائس~, *saúde* ~ساؤده~, *baú* ~باؤ~), mantendo-se o uso do Hamzah como uma opção preferencial (não obrigatória) ao dispor do escritor.

Com o domínio das letras, do balanço de economia, das *Matres Lectionis*, das variantes taquigráficas e das alternâncias morfológicas de plural, você possui toda a base teórica e prática necessária para ler, escrever e apreciar a beleza do **Aljamiado Português**.


# A Gênese do Sistema: Da Inspiração Persa à Hierarquia de Prioridades Ortográficas

Para compreender a alma do Aljamiado Português, é fascinante conhecer a **história do seu desenvolvimento** e os dilemas de design que moldaram a sua estrutura atual.

**1. O Ponto de Partida: A Tentativa de Réplica do Sistema Persa**
No início do projeto, a ideia fundamental foi tentar replicar diretamente o **sistema ortográfico do Persa e do Urdu**:
- Na língua persa, as vogais curtas (/a/, /e/, /o/) são omitidas no fluxo normal da escrita (ou representadas opcionalmente por diacríticos *fatḥah*, *kasrah*, *ḍammah*), enquanto apenas o /ā/ longo (Alif `ا`), o /i/ (Ye `ی`) e o /u/ (Waw `و`) recebem letras explícitas.
- Em português, as vogais **A, O, E** são muito frequentes no discurso, assim como as vogais altas **I, U**.
- Pelo *Princípio da Economia Pura*, parecia perfeito deixar a trilogia **A, O, E** não marcada na escrita (ou dependente de diacríticos), reservando letras explícitas (*Ye* e *Waw*) estritamente para **I** e **U**.

**2. A Evolução: Do Desconforto dos Diacríticos ao Sistema de Matres Lectionis**
Na prática do dia a dia, essa abordagem inicial revelou um grande empecilho: depender de diacríticos (*harakat*) para ler **A, O, E** tornava a escrita manual lenta, poluída e incômoda.

Assim nasceu a grande virada de design do Aljamiado Português: abandonar a dependência de diacríticos e desenvolver um sistema orgânico de **Matres Lectionis por Proximidade Fonética** (Alif `ا`, Waw `و`, Ye `ی`, He `ه`). Cada som vocálico do português passou a ser atraído para a sua letra de suporte foneticamente mais próxima.

**Uso Didático de Diacríticos e Notação de Tanwīn (Ferramenta Pedagógica)**
Para fins estritamente pedagógicos e analíticos de demonstração gráfica em manuais instrucionais, o sistema formaliza a **Notação de Tanwīn Didático** para evidenciar vogais não marcadas ou implícitas no esqueleto consonantal.

*Atenção*: O Tanwīn e os diacríticos **nunca são utilizados na escrita diária normal**, servindo exclusivamente como auxílio didático de aprendizagem:

#+BEGIN_EXPORT html
<div class="course-table-wrapper">
<table class="course-table">
  <thead>
    <tr>
      <th>Diacrítico / Tanwīn</th>
      <th>Nome Árabe</th>
      <th>Função Didática no Aljamiado</th>
      <th>Exemplo Didático</th>
      <th>Transcrição / Significado</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><span class="aljamiado-naskh ar" style="font-size: 1.4rem;">ـً</span></td>
      <td>Fathatan (Tanwīn A)</td>
      <td>Marca <strong>A tónico implícito</strong> em esqueleto consonantal sem Alif</td>
      <td><span class="aljamiado-naskh ar">پرًتكة</span></td>
      <td><i>prática</i> (Pā-Rā com Fathatan + Tā + Kāf + tā marbūṭa)</td>
    </tr>
    <tr>
      <td><span class="aljamiado-naskh ar" style="font-size: 1.4rem;">ـٍ</span></td>
      <td>Kasratan (Tanwīn I)</td>
      <td>Marca <strong>I implícito</strong>, tónico ou átono, em sílaba sem Ye</td>
      <td><span class="aljamiado-naskh ar">مٍنمو</span></td>
      <td><i>mínimo</i> (Mīm com Kasratan + Nūn + Mīm + Waw)</td>
    </tr>
    <tr>
      <td><span class="aljamiado-naskh ar" style="font-size: 1.4rem;">ـٌ</span></td>
      <td>Dammatan (Tanwīn U)</td>
      <td>Marca <strong>U implícito</strong>, tónico ou átono, em sílaba sem Waw</td>
      <td><span class="aljamiado-naskh ar">استٌپدو</span></td>
      <td><i>estúpido</i> (Alif-Sīn-Tā com Dammatan + Pā + Dāl + Waw)</td>
    </tr>
  </tbody>
</table>
</div>
#+END_EXPORT

**3. A Hierarquia de Prioridades Ortográficas (A Arte do Equilíbrio)**
O Aljamiado Português é um sistema baseado no **equilíbrio dinâmico entre a facilidade de escrita e a facilidade de leitura**, variando conforme o público (anotações pessoais rápidas vs. textos instrucionais formais) e o contexto.

Para orientar quando explicitar ou omitir vogais, o sistema obedece a uma **Hierarquia de 4 Prioridades Ortográficas**:

1. **Prioridade 1: Encontros Vocálicos e Hiatos Críticos (Regra de Explicitação Quase Absoluta)**:
   - Em encontros vocálicos e hiatos, a regra geral exige escrever **ambas as letras de suporte vocálico** (*país* `پایس`, *saúde* `ساوده`, *raiz* `رایز`, *meu* `میو`).
   - *Exceção Inteligente de Economia*: Se a omissão de uma vogal num hiato não causar absolutamente nenhuma ambiguidade com qualquer outra palavra do português, ela pode ser dispensada.
   - *Exemplo Notável*: A palavra **hiato** pode ser grafada como **`هیتو`** (*He + Ye + Tā + Waw*). Quando o contexto permite recuperar a palavra, pode-se omitir o Alif nesse hiato.

2. **Prioridade 2: Oxítonas Tónicas e Vogais Acentuadas**:
   - Vogais que carregam o pico de intensidade silábica ou acentuação gráfica tónica devem manter seus suportes vocálicos explícitos para ancorar a tonicidade (*fé* `فی`, *até* `اتی`, *pó* `پو`, *riqueza* `ریكزة`, *vida* `ویدة`).

3. **Prioridade 3: Vogais Altas (I / U) e Redução de Polissílabos**:
   - Vogais altas *I* e *U* geralmente usam *Ye* e *Waw*, mas em palavras extensas e redundantes, podem ser reduzidas defectivamente no regime econômico (*generosidade* `جنرزدده`, *oportunidade* `اپرتوندده`).

4. **Prioridade 4: O Equilíbrio em Função do Público e da Agilidade**:
   - Em manuscritos pessoais rápidos ou notas privadas, o escritor desliza livremente em direção ao *Modo Econômico*. Em textos públicos ou pedagógicos para iniciantes, o texto desliza para o *Modo Didático Explícito*.

**4. A Navegação Orgânica, a Autonomia e o Gosto Pessoal**
É fundamental ressaltar que o objetivo final deste sistema **não é aprisionar o escritor numa camisa de força ortográfica**, mas sim conceder-lhe **autonomia e proficiência intuitiva**:
- À medida que ganha prática na escrita, o estudante aprende a **navegar o espectro de grafias possíveis de forma orgânica**, descobrindo na ponta da pena quando poupar traços e quando explicitá-los.
- A escolha da variante ortográfica dentro da escala é também um reflexo da **sensibilidade estética e do gosto pessoal de cada escriba**: dois leitores/escritores fluentes podem grafar a mesma palavra com matizes ligeiramente diferentes (ex.: *sabedoria* como `سبدریة` ou `سبدوریا`), e **ambos os estilos permanecem 100% corretos, legíveis e expressivos**.

**Tabela Expositiva do Paradigma de Prioridades Ortográficas:**

#+BEGIN_EXPORT html
<div class="course-table-wrapper">
<table class="course-table">
  <thead>
    <tr>
      <th>Nível de Prioridade</th>
      <th>Foco Ortográfico</th>
      <th>Exemplo em Português</th>
      <th>Grafia no Aljamiado</th>
      <th>Justificativa & Dinâmica de Navegação</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>Prioridade 1</strong></td>
      <td>Encontros Vocálicos e Hiatos Críticos</td>
      <td>país / saúde / hiato</td>
      <td><span class="aljamiado-naskh ar">پایس</span> / <span class="aljamiado-naskh ar">ساوده</span> / <span class="aljamiado-naskh ar">هیتو</span></td>
      <td>Grafam-se ambos os suportes vocálicos. Admite-se a omissão em <i>hiato</i> (<span class="aljamiado-naskh ar">هیتو</span>) por falta de homógrafo colidente.</td>
    </tr>
    <tr>
      <td><strong>Prioridade 2</strong></td>
      <td>Oxítonas Tónicas e Vogais Acentuadas</td>
      <td>fé / pó / até / riqueza</td>
      <td><span class="aljamiado-naskh ar">فی</span> / <span class="aljamiado-naskh ar">پو</span> / <span class="aljamiado-naskh ar">اتی</span> / <span class="aljamiado-naskh ar">ریكزة</span></td>
      <td>Mantém-se o suporte vocálico explícito (<span class="aljamiado-naskh ar">ی</span>, <span class="aljamiado-naskh ar">و</span>, <span class="aljamiado-naskh ar">ی</span>) para fixar a tonicidade silábica.</td>
    </tr>
    <tr>
      <td><strong>Prioridade 3</strong></td>
      <td>Vogais Altas (I/U) em Polissílabos</td>
      <td>generosidade / oportunidade</td>
      <td><span class="aljamiado-naskh ar">جنرزدده</span> / <span class="aljamiado-naskh ar">اپرتوندده</span></td>
      <td>Vogais altas e pré-tónicas podem ser descartadas em palavras longas pelo esqueleto consonantal extenso.</td>
    </tr>
    <tr>
      <td><strong>Prioridade 4 (Estilo)</strong></td>
      <td>Navegação Orgânica & Gosto Pessoal</td>
      <td>sabedoria</td>
      <td><span class="aljamiado-naskh ar">سبدریة</span> (compacto) vs. <span class="aljamiado-naskh ar">سبدوریا</span> (vocalizado)</td>
      <td>O escriba flui entre a compacidade manual rápida e a elegância vocalizada segundo seu gosto pessoal.</td>
    </tr>
  </tbody>
</table>
</div>
#+END_EXPORT

Esta busca constante por **equilíbrio entre prioridades** é o que torna a escrita no Aljamiado Português uma experiência viva, versátil e profundamente gratificante.


# Matriz de formas posicionais

As formas dependem das ligações na escrita. Uma letra pode estar no fim de uma palavra e ter forma isolada, como o rā em *ver* (ور). O traço (ـ) mostra o lado da ligação. O travessão (—) indica uma forma que a letra não admite.

#+BEGIN_EXPORT html
<div class="course-table-wrapper">
<table class="course-table">
  <thead>
    <tr>
      <th>Letra</th>
      <th>Nome</th>
      <th>Forma Isolada</th>
      <th>Forma Inicial</th>
      <th>Forma Medial</th>
      <th>Forma Final</th>
    </tr>
  </thead>
  <tbody>
    <tr><td><strong>ا</strong></td><td>Alif</td><td><span class="aljamiado-naskh ar">ا</span><br><span class="aljamiado-naskh ar">ا</span> (<i>a</i>), <span class="aljamiado-naskh ar">ژا</span> (<i>já</i>)</td><td>&mdash;</td><td>&mdash;</td><td><span class="aljamiado-naskh ar">ـا</span></td></tr>
    <tr><td><strong>ب</strong></td><td>Bā</td><td><span class="aljamiado-naskh ar">ب</span></td><td><span class="aljamiado-naskh ar">بـ</span><br><span class="aljamiado-naskh ar">بوة</span> (<i>boa</i>)</td><td><span class="aljamiado-naskh ar">ـبـ</span><br><span class="aljamiado-naskh ar">سبدریة</span> (<i>sabedoria</i>)</td><td><span class="aljamiado-naskh ar">ـب</span><br><span class="aljamiado-naskh ar">سب</span> (<i>sob</i>)</td></tr>
    <tr><td><strong>پ</strong></td><td>Pā</td><td><span class="aljamiado-naskh ar">پ</span><br><span class="aljamiado-naskh ar">زاپ</span> (<i>zap</i>)</td><td><span class="aljamiado-naskh ar">پـ</span><br><span class="aljamiado-naskh ar">پرة</span> (<i>para</i>)</td><td><span class="aljamiado-naskh ar">ـپـ</span><br><span class="aljamiado-naskh ar">اسپرنچة</span> (<i>esperança</i>)</td><td><span class="aljamiado-naskh ar">ـپ</span></td></tr>
    <tr><td><strong>ت</strong></td><td>Tā</td><td><span class="aljamiado-naskh ar">ت</span></td><td><span class="aljamiado-naskh ar">تـ</span><br><span class="aljamiado-naskh ar">تو</span> (<i>tu</i>), <span class="aljamiado-naskh ar">تودو</span> (<i>tudo</i>), <span class="aljamiado-naskh ar">فروتو</span> (<i>fruto</i>), <span class="aljamiado-naskh ar">اتی</span> (<i>até</i>)</td><td><span class="aljamiado-naskh ar">ـتـ</span></td><td><span class="aljamiado-naskh ar">ـت</span></td></tr>
    <tr><td><strong>ج</strong></td><td>Jīm</td><td><span class="aljamiado-naskh ar">ج</span></td><td><span class="aljamiado-naskh ar">جـ</span><br><span class="aljamiado-naskh ar">جنته</span> (<i>gente</i>), <span class="aljamiado-naskh ar">جنرزدده</span> (<i>generosidade</i>), <span class="aljamiado-naskh ar">جم</span> (<i>gem</i>)</td><td><span class="aljamiado-naskh ar">ـجـ</span></td><td><span class="aljamiado-naskh ar">ـج</span></td></tr>
    <tr><td><strong>چ</strong></td><td>Chā</td><td><span class="aljamiado-naskh ar">چ</span></td><td><span class="aljamiado-naskh ar">چـ</span><br><span class="aljamiado-naskh ar">چه</span> (<i>cê</i>), <span class="aljamiado-naskh ar">چدده</span> (<i>cidade</i>), <span class="aljamiado-naskh ar">وچه</span> (<i>você</i>)</td><td><span class="aljamiado-naskh ar">ـچـ</span><br><span class="aljamiado-naskh ar">فیچو</span> (<i>fixo</i>)</td><td><span class="aljamiado-naskh ar">ـچ</span></td></tr>
    <tr><td><strong>د</strong></td><td>Dāl</td><td><span class="aljamiado-naskh ar">د</span><br><span class="aljamiado-naskh ar">ده</span> (<i>de</i>), <span class="aljamiado-naskh ar">دو</span> (<i>do</i>)</td><td>&mdash;</td><td>&mdash;</td><td><span class="aljamiado-naskh ar">ـد</span><br><span class="aljamiado-naskh ar">ویدة</span> (<i>vida</i>)</td></tr>
    <tr><td><strong>ر</strong></td><td>Rā</td><td><span class="aljamiado-naskh ar">ر</span><br><span class="aljamiado-naskh ar">ریو</span> (<i>rio</i>), <span class="aljamiado-naskh ar">روة</span> (<i>rua</i>), <span class="aljamiado-naskh ar">ور</span> (<i>ver</i>)</td><td>&mdash;</td><td>&mdash;</td><td><span class="aljamiado-naskh ar">ـر</span><br><span class="aljamiado-naskh ar">مر</span> (<i>mar</i>)</td></tr>
    <tr><td><strong>ز</strong></td><td>Zāy</td><td><span class="aljamiado-naskh ar">ز</span><br><span class="aljamiado-naskh ar">زه</span> (<i>zé</i>), <span class="aljamiado-naskh ar">زرو</span> (<i>zero</i>), <span class="aljamiado-naskh ar">ترز</span> (<i>traz</i>)</td><td>&mdash;</td><td>&mdash;</td><td><span class="aljamiado-naskh ar">ـز</span><br><span class="aljamiado-naskh ar">پز</span> (<i>paz</i>)</td></tr>
    <tr><td><strong>ژ</strong></td><td>Žā</td><td><span class="aljamiado-naskh ar">ژ</span><br><span class="aljamiado-naskh ar">ژا</span> (<i>já</i>), <span class="aljamiado-naskh ar">ژغو</span> (<i>jogo</i>)</td><td>&mdash;</td><td>&mdash;</td><td><span class="aljamiado-naskh ar">ـژ</span><br><span class="aljamiado-naskh ar">هژه</span> (<i>hoje</i>)</td></tr>
    <tr><td><strong>س</strong></td><td>Sīn</td><td><span class="aljamiado-naskh ar">س</span></td><td><span class="aljamiado-naskh ar">سـ</span><br><span class="aljamiado-naskh ar">سه</span> (<i>se</i>), <span class="aljamiado-naskh ar">سوة</span> (<i>sua</i>)</td><td><span class="aljamiado-naskh ar">ـسـ</span><br><span class="aljamiado-naskh ar">پرچسو</span> (<i>processo</i>)</td><td><span class="aljamiado-naskh ar">ـس</span><br><span class="aljamiado-naskh ar">مس</span> (<i>mas</i>)</td></tr>
    <tr><td><strong>ش</strong></td><td>Shīn</td><td><span class="aljamiado-naskh ar">ش</span><br><span class="aljamiado-naskh ar">فلاش</span> (<i>flash</i>)</td><td><span class="aljamiado-naskh ar">شـ</span><br><span class="aljamiado-naskh ar">شا</span> (<i>chá</i>), <span class="aljamiado-naskh ar">شوه</span> (<i>chave</i>)</td><td><span class="aljamiado-naskh ar">ـشـ</span><br><span class="aljamiado-naskh ar">لیشو</span> (<i>lixo</i>)</td><td><span class="aljamiado-naskh ar">ـش</span></td></tr>
    <tr><td><strong>ف</strong></td><td>Fā</td><td><span class="aljamiado-naskh ar">ف</span><br><span class="aljamiado-naskh ar">اف</span> (<i>off</i>)</td><td><span class="aljamiado-naskh ar">فـ</span><br><span class="aljamiado-naskh ar">فی</span> (<i>fé</i>), <span class="aljamiado-naskh ar">فز</span> (<i>faz</i>), <span class="aljamiado-naskh ar">پرفسرة</span> (<i>professora</i>)</td><td><span class="aljamiado-naskh ar">ـفـ</span></td><td><span class="aljamiado-naskh ar">ـف</span></td></tr>
    <tr><td><strong>ك</strong></td><td>Kāf</td><td><span class="aljamiado-naskh ar">ك</span></td><td><span class="aljamiado-naskh ar">كـ</span><br><span class="aljamiado-naskh ar">كه</span> (<i>que</i>), <span class="aljamiado-naskh ar">كدة</span> (<i>cada</i>)</td><td><span class="aljamiado-naskh ar">ـكـ</span><br><span class="aljamiado-naskh ar">بوسكة</span> (<i>busca</i>)</td><td><span class="aljamiado-naskh ar">ـك</span><br><span class="aljamiado-naskh ar">چك</span> (<i>check</i>)</td></tr>
    <tr><td><strong>غ</strong></td><td>Ghayn</td><td><span class="aljamiado-naskh ar">غ</span></td><td><span class="aljamiado-naskh ar">غـ</span><br><span class="aljamiado-naskh ar">غوستی</span> (<i>gostei</i>), <span class="aljamiado-naskh ar">غیة</span> (<i>guia</i>), <span class="aljamiado-naskh ar">آغوة</span> (<i>água</i>)</td><td><span class="aljamiado-naskh ar">ـغـ</span></td><td><span class="aljamiado-naskh ar">ـغ</span><br><span class="aljamiado-naskh ar">بلغ</span> (<i>blog</i>)</td></tr>
    <tr><td><strong>ل</strong></td><td>Lām</td><td><span class="aljamiado-naskh ar">ل</span></td><td><span class="aljamiado-naskh ar">لـ</span><br><span class="aljamiado-naskh ar">إله</span> (<i>ele</i>), <span class="aljamiado-naskh ar">لوز</span> (<i>luz</i>)</td><td><span class="aljamiado-naskh ar">ـلـ</span><br><span class="aljamiado-naskh ar">پلو</span> (<i>pelo</i>)</td><td><span class="aljamiado-naskh ar">ـل</span><br><span class="aljamiado-naskh ar">سل</span> (<i>sol</i>)</td></tr>
    <tr><td><strong>م</strong></td><td>Mīm</td><td><span class="aljamiado-naskh ar">م</span></td><td><span class="aljamiado-naskh ar">مـ</span><br><span class="aljamiado-naskh ar">مه</span> (<i>me</i>), <span class="aljamiado-naskh ar">مویتو</span> (<i>muito</i>)</td><td><span class="aljamiado-naskh ar">ـمـ</span><br><span class="aljamiado-naskh ar">كمو</span> (<i>como</i>)</td><td><span class="aljamiado-naskh ar">ـم</span><br><span class="aljamiado-naskh ar">بم</span> (<i>bom</i>)</td></tr>
    <tr><td><strong>ن</strong></td><td>Nūn</td><td><span class="aljamiado-naskh ar">ن</span><br><span class="aljamiado-naskh ar">ان</span> (<i>on</i>)</td><td><span class="aljamiado-naskh ar">نـ</span><br><span class="aljamiado-naskh ar">نة</span> (<i>na</i>), <span class="aljamiado-naskh ar">ناو</span> (<i>não</i>), <span class="aljamiado-naskh ar">انالیزه</span> (<i>análise</i>)</td><td><span class="aljamiado-naskh ar">ـنـ</span></td><td><span class="aljamiado-naskh ar">ـن</span></td></tr>
    <tr><td><strong>و</strong></td><td>Waw</td><td><span class="aljamiado-naskh ar">و</span><br><span class="aljamiado-naskh ar">و</span> (<i>o</i>), <span class="aljamiado-naskh ar">او</span> (<i>ou</i>), <span class="aljamiado-naskh ar">لیورو</span> (<i>livro</i>)</td><td>&mdash;</td><td>&mdash;</td><td><span class="aljamiado-naskh ar">ـو</span><br><span class="aljamiado-naskh ar">لیورو</span> (<i>livro</i>)</td></tr>
    <tr><td><strong>ه</strong></td><td>He</td><td><span class="aljamiado-naskh ar">ه</span> (<i>e</i>)</td><td><span class="aljamiado-naskh ar">هـ</span><br><span class="aljamiado-naskh ar">هنرة</span> (<i>honra</i>), <span class="aljamiado-naskh ar">همم</span> (<i>homem</i>)</td><td><span class="aljamiado-naskh ar">ـهـ</span><br><span class="aljamiado-naskh ar">كهو</span> (<i>carro</i>)</td><td><span class="aljamiado-naskh ar">ـه</span></td></tr>
    <tr><td><strong>ة</strong></td><td>Tā marbūṭa</td><td><span class="aljamiado-naskh ar">ة</span><br><span class="aljamiado-naskh ar">دة</span> (<i>da</i>), <span class="aljamiado-naskh ar">بوة</span> (<i>boa</i>)</td><td>&mdash;</td><td>&mdash;</td><td><span class="aljamiado-naskh ar">ـة</span><br><span class="aljamiado-naskh ar">سبدریة</span> (<i>sabedoria</i>)</td></tr>
    <tr><td><strong>ی</strong></td><td>Ye</td><td><span class="aljamiado-naskh ar">ی</span></td><td><span class="aljamiado-naskh ar">یـ</span><br><span class="aljamiado-naskh ar">یلومنة</span> (<i>ilumina</i>)</td><td><span class="aljamiado-naskh ar">ـیـ</span><br><span class="aljamiado-naskh ar">مینیة</span> (<i>minha</i>)</td><td><span class="aljamiado-naskh ar">ـی</span><br><span class="aljamiado-naskh ar">اتی</span> (<i>até</i>)</td></tr>
  </tbody>
</table>
</div>
#+END_EXPORT

---

**Parabéns!** Você concluiu o percurso gradual do **Aljamiado Português**. Para uma referência formal completa e aprofundamento nas regras linguísticas e no corpus de frases, consulte a [[file:index.org][Especificação Ortográfica Principal (index.org)]].
