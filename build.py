#!/usr/bin/env python3
import os
import re

def convert_org_to_md(org_path, md_path):
    if not os.path.exists(org_path):
        print(f"Error: {org_path} not found.")
        return

    with open(org_path, "r", encoding="utf-8") as f:
        org_content = f.read()

    md_content = org_content
    # Convert org headers (* Heading -> # Heading)
    md_content = re.sub(r'^\* (.*)$', r'# \1', md_content, flags=re.MULTILINE)
    md_content = re.sub(r'^\*\* (.*)$', r'## \1', md_content, flags=re.MULTILINE)
    md_content = re.sub(r'^\*\*\* (.*)$', r'### \1', md_content, flags=re.MULTILINE)
    # Org links to headings use the rendered heading as the Markdown fragment.
    def heading_link(match):
        heading, label = match.groups()
        slug = re.sub(r'[^\w -]', '', heading.lower()).replace(' ', '-')
        return f'[{label}](#{slug})'

    md_content = re.sub(r'\[\[\*([^\]]+)\]\[([^\]]+)\]\]', heading_link, md_content)
    # Internal links [[#anchor][label]] -> label
    md_content = re.sub(r'\[\[#.*?\]\[(.*?)\]\]', r'\1', md_content)

    with open(md_path, "w", encoding="utf-8") as f:
        f.write(md_content)
    print(f"Successfully updated {md_path} from {org_path}")

def format_isolated_he(text):
    # A final he is unjoined after a space or a right-joining letter.
    return re.sub(
        r'(?<![\u0600-\u06ff\u200d])ه(?![\u0600-\u06ff\u200d])'
        r'|(?<=[اآأإؤودذرزژ])ه(?![\u0600-\u06ff\u200d])',
        '<span class="he-isolado">ه</span>',
        text,
    )


def update_pt_cards():
    html_path = "pt/index.html"
    sentences = [
        {
            "id": 1,
            "title": "Frase 1 — Saudação e Bênção",
            "pt": "Que a paz e as bênçãos de Allah estejam com o profeta Muhammad e sua família.",
            "ipa": "[ki a paz i az ˈbẽsɐ̃w̃z dʒi aˈla isˈteʒɐ̃w̃ kõ u pɾoˈfɛtɐ muˈhamadʒi i ˈsuɐ faˈmiʎɐ]",
            "aljamiado": "كه ا پز ه اس بنچوس ده اللّٰه استژم كم و پرفتة محمّد ه سوة فمیلیة.",
            "notes": "He em كه e tā marbūṭa em سوة e فمیلیة, sufixo nominal sīn (اس, بنچوس), Zāy em پز, Allah (اللّٰه), Muhammad com Ḥā/7 (محمّد)."
        },
        {
            "id": 2,
            "title": "Frase 2 — Busca pelo Conhecimento",
            "pt": "A busca pelo conhecimento é um dever de todos.",
            "ipa": "[a ˈbuskɐ ˈpelu koɲesiˈmẽtu ɛ ũ deˈveɾ dʒi ˈtodus]",
            "aljamiado": "ا بوسكة پلو كنیچمنتو اه اوم دویر ده تدوس.",
            "notes": "Chā para C brando (كنیچمنتو com i átono implícito), um estritamente como اوم (Alif-Waw-Mīm), dever (دویر), distinto de dor (دور) e dar (در), plural nominal com Sīn (تدوس)."
        },
        {
            "id": 3,
            "title": "Frase 3 — Paciência e Gratidão",
            "pt": "A paciência e a gratidão trazem paz e sabedoria ao coração.",
            "ipa": "[a pasiˈẽsjɐ i a ɡɾatʃiˈdɐ̃w̃ ˈtɾazẽj̃ paz i sabedoˈɾiɐ aw koɾaˈsɐ̃w̃]",
            "aljamiado": "ا پچنچیة ه ا غرتیداو ترزم پز ه سبدریة او كرچاو.",
            "notes": "Chā para C brando (پچنچیة), sabedoria sem Waw (سبدریة), Zāy em ترزم e پز, ditongo nasal (غرتیداو, كرچاو), contração ao (او)."
        },
        {
            "id": 4,
            "title": "Frase 4 — Acolhimento e Comunidade",
            "pt": "Seja muito bem-vindo à nossa comunidade.",
            "ipa": "[ˈseʒɐ ˈmũj̃tu bẽj̃ ˈvĩdu a ˈnɔsɐ komuniˈdadʒi]",
            "aljamiado": "سژة مویتو بم-ویندو آ نسة كموندده.",
            "notes": "Žā para o J de seja (سژة), hífen ou separador digital sem largura (ZWNJ) (بم-ویندو / بم‌ویندو), Alif Madd inicial (آ), comunidade sem Ye para o i átono (كموندده)."
        },
        {
            "id": 5,
            "title": "Frase 5 — Boas Ações e Palavras Sinceras",
            "pt": "As boas ações e as palavras sinceras transformam o mundo.",
            "ipa": "[az ˈboɐz aˈsõj̃z i as paˈlavɾas sĩˈsɛɾas tɾɐ̃sˈfɔɾmɐ̃w̃ u ˈmũdu]",
            "aljamiado": "اس بواس اچوس ه اس پلورس سینچرس ترنسفرمم و مندو.",
            "notes": "Plurais nominais com sīn (اس, بواس, اچوس, پلورس, سینچرس), -am verbal defectivo (ترنسفرمم)."
        },
        {
            "id": 6,
            "title": "Frase 6 — Trabalho e Estudo",
            "pt": "Que Deus abençoe o seu trabalho e os seus estudos.",
            "ipa": "[ki dewz abẽˈsoi u sew tɾaˈbaʎu i us sewz isˈtudus]",
            "aljamiado": "كه دیوس ابنچوه و سیو تربلیو ه وس سیوس استودس.",
            "notes": "Lām-Ye em تربلیو, sufixo nominal sīn em plurais (وس, سیوس, استودس)."
        },
        {
            "id": 7,
            "title": "Frase 7 — Sabedoria e Justiça",
            "pt": "A verdade e a justiça iluminam o caminho dos homens.",
            "ipa": "[a veɾˈdadʒi i a ʒusˈtʃisɐ iluˈmĩnɐ̃w̃ u kaˈmĩɲu duz ˈomẽj̃s]",
            "aljamiado": "ا وردده ه ا ژستچة یلومنم و كمینیو دس همنس.",
            "notes": "Nūn-Ye em كمینیو, assimilação nasal m → n no plural (همنس), -am verbal defectivo com Ye inicial e sem i atónico (یلومنم), justiça sem ye atónico (ژستچة)."
        },
        {
            "id": 8,
            "title": "Frase 8 — Generosidade",
            "pt": "A verdadeira riqueza está na generosidade do coração.",
            "ipa": "[a veɾdaˈdejɾɐ hiˈkezɐ isˈta na ʒeneɾoziˈdadʒi du koɾaˈsɐ̃w̃]",
            "aljamiado": "ا ورددیرة ریكزة استا نة جنرزدده دو كرچاوم.",
            "notes": "Rā em riqueza (ریكزة) por regra de R- inicial (reservando Hā ه para H mudo em هنرة), Jīm para G brando (جنرزدده), Zāy intervocálico, verdadeira com ye no ditongo ei (ورددیرة), generosidade sem ye (جنرزدده), -ção com AOM (كرچاوم)."
        },
        {
            "id": 9,
            "title": "Frase 9 — Oportunidade e Recomeço",
            "pt": "Cada novo dia é uma oportunidade para fazer o bem.",
            "ipa": "[ˈkadɐ ˈnovu ˈdʒiɐ ɛ ˈũmɐ opoɾtuniˈdadʒi ˈpaɾɐ faˈzeɾ u bẽj̃]",
            "aljamiado": "كدة نوو دیة اه اومة اپرتندده پرة فزر و بم.",
            "notes": "uma aqui como اومة (Alif-Waw-Mīm–tā marbūṭa), minimização defectiva (كدة, اپرتندده com u átono implícito, پرة), oportunidade sem ye (اپرتندده), infinitivo verbal (فزر)."
        },
        {
            "id": 10,
            "title": "Frase 10 — União e Harmonia",
            "pt": "A união de corações sinceros constrói uma vida cheia de paz.",
            "ipa": "[a uniˈɐ̃w̃ dʒi koɾaˈsõj̃s sĩˈsɛɾus kõsˈtɾɔj ˈũmɐ ˈvidɐ ˈʃejɐ dʒi pas]",
            "aljamiado": "ا انیاوم ده كرچویس سینچرس كنستروی اومة ویدة شیة ده پز.",
            "notes": "uma aqui como اومة, união com AOM (انیاوم), corações com Waw–Ye–Sīn (كرچویس), Shīn para CH em cheia com tā marbūṭa (شیة), Zāy em پز."
        },
        {
            "id": 11,
            "title": "Frase 11 — Sabedoria e Razão",
            "pt": "A sabedoria ilumina a mente e o conhecimento fortalece a alma.",
            "ipa": "[a sabedoˈɾiɐ iluˈmĩnɐ a ˈmẽtʃi i u koɲesiˈmẽtu foɾtaˈlɛsi a ˈawmɐ]",
            "aljamiado": "ا سبدریة یلومنة ا منته ه و كنیچمنتو فرتلچه ا المة.",
            "notes": "sabedoria sem Waw (سبدریة), Ye inicial e sem i atónico em یلومنة, conhecimento com i átono implícito em palavra longa (كنیچمنتو), Alif em المة, C brando em فرتلچه (Chā), He final."
        },
        {
            "id": 12,
            "title": "Frase 12 — Semeadores de Esperança",
            "pt": "Os homens de bem semeiam a esperança e colhem a justiça.",
            "ipa": "[uz ˈomẽj̃z dʒi bẽj̃ seˈmejɐ̃w̃ a espeˈɾɐ̃sɐ i ˈkɔʎẽj̃ a ʒusˈtʃisɐ]",
            "aljamiado": "وس همنس ده بم سمیم ا اسپرنچة ه كولیه ا ژستچة.",
            "notes": "Assimilação nasal (همنس), ditongo ei (سمیم), Lām-Ye + He em كولیه (lh para contrastar com cole), Žā em ژستچة sem ye final (ژستچة)."
        },
        {
            "id": 13,
            "title": "Frase 13 — Caminho da Verdade",
            "pt": "A luz da verdade guia os nossos passos pelo caminho da paz.",
            "ipa": "[a luz da veɾˈdadʒi ˈɡiɐ uz ˈnɔsus ˈpasus ˈpelu kaˈmĩɲu da pas]",
            "aljamiado": "ا لوز دة وردده غیة وس نسوس پسوس پلو كمینیو دة پز.",
            "notes": "Zāy final em لوز e پز, Sīn para o ss intervocálico em نسوس e پسوس com sufixo sīn."
        },
        {
            "id": 14,
            "title": "Frase 14 — Palavras de Fé",
            "pt": "As palavras de fé e amor renovam os corações dos homens.",
            "ipa": "[as paˈlavɾaz dʒi fɛ i aˈmoɾ heˈnɔvɐ̃w̃ us koɾaˈsõj̃z duz ˈomẽj̃s]",
            "aljamiado": "اس پلورس ده فی ه امور رنوم وس كرچویس دس همنس.",
            "notes": "Rā em renovam (رنوم) por regra de R- inicial (reservando Hā ه para H mudo em هنرة), um só Waw em renovam (رنوم), -am verbal defectivo, corações com Waw–Ye–Sīn (كرچویس), plurais nominais sīn."
        },
        {
            "id": 15,
            "title": "Frase 15 — Busca pela Felicidade",
            "pt": "Quem busca a sabedoria encontra a verdadeira felicidade na vida.",
            "ipa": "[kẽj̃ ˈbuskɐ a sabedoˈɾiɐ ẽˈkõtɾɐ a veɾdaˈdejɾɐ felisiˈdadʒi na ˈvidɐ]",
            "aljamiado": "كم بوسكة ا سبدریة انكنترة ا ورددیرة فلچدده نة ویدة.",
            "notes": "Kāf para Q (كم), sabedoria sem Waw (سبدریة), C brando em فلچدده (Chā), verdadeira com ye no ditongo ei (ورددیرة), felicidade sem ye (فلچدده), He final."
        },
        {
            "id": 16,
            "title": "Frase 16 — Reflexão e Honra",
            "pt": "Um bom amigo traz honra e alegria para a nossa casa.",
            "ipa": "[ũ bõ aˈmiɡu tɾaz ˈõhɐ i aleˈɡɾiɐ ˈpaɾɐ a ˈnɔsɐ ˈkazɐ]",
            "aljamiado": "اوم بم امیغو ترز هنرة ه الغریة پرة ا نسة كزة.",
            "notes": "um estritamente como اوم (Alif-Waw-Mīm), Hā em هنرة (h inicial mudo), exigindo Rā inicial em R- (ریكزة, رنوم, ریوس) para desambiguação, Zāy em كزة (casa /z/), Sīn para ss em نسة (nossa /s/)."
        },
        {
            "id": 17,
            "title": "Frase 17 — União da Família",
            "pt": "Os filhos e as filhas escutam os conselhos dos pais.",
            "ipa": "[us ˈfiʎuz i as ˈfiʎaz isˈkutɐ̃w̃ us kõˈseʎuz dus pajs]",
            "aljamiado": "وس فیلیوس ه اس فیلیاس اسكوتم وس كنسیلیوس دس پایس.",
            "notes": "Lām-Ye para LH (فیلیوس, فیلیاس, كنسیلیوس), filhas com a base flexionada + sīn (فیلیاس), plurais nominais sīn, -am verbal (اسكوتم)."
        },
        {
            "id": 18,
            "title": "Frase 18 — Trabalho e Perseverança",
            "pt": "A paciência é uma virtude que transforma os maus momentos.",
            "ipa": "[a pasiˈẽsjɐ ɛ ˈũmɐ viɾˈtudʒi ki tɾɐ̃sˈfɔɾmɐ uz mawz moˈmẽtus]",
            "aljamiado": "ا پچنچیة اه اومة ورتوده كه ترنسفرمة وس ماوس مومنتس.",
            "notes": "uma aqui como اومة, Chā em پچنچیة, Waw para V em ورتوده (opção aceitável com Waw), maus em ماوس (mau ماو + plural sīn), momentos sem waw atónico (مومنتس), plurais sīn."
        },
        {
            "id": 19,
            "title": "Frase 19 — Esperança no Amanhã",
            "pt": "Quem planta a justiça colhe um futuro de paz e prosperidade.",
            "ipa": "[kẽj̃ ˈplɐ̃tɐ a ʒusˈtʃisɐ ˈkɔʎi ũ fuˈtuɾu dʒi paz i pɾospeɾiˈdadʒi]",
            "aljamiado": "كم پلنتة ا ژستچة كولیه اوم فوتورو ده پز ه پرسپردده.",
            "notes": "um estritamente como اوم, Žā em ژستچة sem ye final, Lām-Ye + He em كولیه (lh), futuro com ambos Waws (فوتورو) para desambiguar com faturo, Zāy em پز, prosperidade sem ye (پرسپردده)."
        },
        {
            "id": 20,
            "title": "Frase 20 — Caminho e Destino",
            "pt": "As palavras voam com o vento, mas as boas obras permanecem.",
            "ipa": "[as paˈlavɾaz ˈvoɐ̃w̃ kõ u ˈvẽtu maz az ˈboɐz ˈɔbɾas peɾmaˈnesẽj̃]",
            "aljamiado": "اس پلورس ووام كم و ونتو، مس اس بواس ابرس پرمنچم.",
            "notes": "Plurais nominais sīn (پلورس, بواس, ابرس), voam com Waw-Waw-Alif-Mīm (ووام), C brando em پرمنچم (Chā), -em verbal (پرمنچم)."
        },
        {
            "id": 21,
            "title": "Frase 21 — Conhecimento e Luz",
            "pt": "O estudo constante ilumina o espírito e abre a mente.",
            "ipa": "[u isˈtudu kõsˈtɐ̃tʃi iluˈmĩnɐ u isˈpiɾitu i ˈabɾi a ˈmẽtʃi]",
            "aljamiado": "و استودو كنستنته یلومنة و اسپرتو ه ابره ا منته.",
            "notes": "Alif inicial de suporte (استودو), ilumina com Ye inicial e sem i atónico (یلومنة), espírito sem ye atónico (اسپرتو), He final em كنستنته, منته."
        },
        {
            "id": 22,
            "title": "Frase 22 — Respeito e Modéstia",
            "pt": "Um homem sábio fala com humildade e ouve com atenção.",
            "ipa": "[ũ ˈomẽj̃ ˈsabju ˈfalɐ kõ umiwˈdadʒi i ˈowvi kõ atẽˈsɐ̃w̃]",
            "aljamiado": "اوم همم سابیو فلة كم اوملدده ه وو كم اتنچاوم.",
            "notes": "um estritamente como اوم, assimilação nasal همم, Alif inicial em اوملدده (humildade), ditongo nasal -ção → اتنچاوم com AOM."
        },
        {
            "id": 23,
            "title": "Frase 23 — Semeando Bondade",
            "pt": "Uma boa ação traz uma grande recompensa no coração.",
            "ipa": "[ˈũmɐ ˈboɐ aˈsɐ̃w̃ tɾaz ˈũmɐ ˈɡɾɐ̃dʒi hekõˈpẽsɐ nu koɾaˈsɐ̃w̃]",
            "aljamiado": "اومة بوة اچاوم ترز اومة غرنده ركمپنسة نو كرچاوم.",
            "notes": "uma aqui como اومة, ação com AOM (اچاوم), coração com AOM (كرچاوم), Rā em recompensa (ركمپنسة) por regra de R- inicial (reservando Hā ه para H mudo em هنرة), Zāy em ترز."
        },
        {
            "id": 24,
            "title": "Frase 24 — Diálogo e Concórdia",
            "pt": "A verdade une as pessoas e constrói a verdadeira paz.",
            "ipa": "[a veɾˈdadʒi ˈũni as peˈsoɐz i kõsˈtɾɔj a veɾdaˈdejɾɐ pas]",
            "aljamiado": "ا وردده اونه اس پسوس ه كنستروی ا ورددیرة پز.",
            "notes": "Sīn para ss em پسوس com sufixo sīn, ditongo oi em كنستروی, Zāy em پز, verdadeira com ye no ditongo ei (ورددیرة)."
        },
        {
            "id": 25,
            "title": "Frase 25 — O Mar e o Horizonte",
            "pt": "Os rios correm para o mar e renovam as águas da terra.",
            "ipa": "[uz ˈhius ˈkɔhẽj̃ ˈpaɾɐ u maɾ i heˈnɔvɐ̃w̃ az ˈaɡwɐz da ˈtɛhɐ]",
            "aljamiado": "وس ریوس كهم پرة و مر ه رنوم اس اغوس دة تهة.",
            "notes": "Rā para R inicial em ریوس e رنوم (desambiguando com Hā mudo هنرة), um só Waw em renovam (رنوم), He para RR intervocálico em كهم e تهة, desinência verbal -em defectiva (كهم), plurais sīn (ریوس, اغوس)."
        }
    ]

    cards_html = []
    for s in sentences:
        aljamiado = format_isolated_he(s["aljamiado"])
        notes = format_isolated_he(s["notes"])
        card = f'''    <div class="card">
      <div class="card-meta">{s["title"]}</div>
      <div class="pt">{s["pt"]}</div>
      <div class="ipa">{s["ipa"]}</div>
      <div class="perso-arabic ar aljamiado-nastaliq nastaliq-card-row">{aljamiado}</div>
      <div class="perso-arabic ar aljamiado-naskh naskh-card-row">{aljamiado}</div>
      <div class="notes">{notes}</div>
    </div>'''
        cards_html.append(card)

    cards_block = "\n\n".join(cards_html)

    if os.path.exists(html_path):
        with open(html_path, "r", encoding="utf-8") as f:
            html_content = f.read()

        if "<!-- CORPUS_START -->" in html_content and "<!-- CORPUS_END -->" in html_content:
            pattern = r'<!-- CORPUS_START -->.*?<!-- CORPUS_END -->'
            replacement = '<!-- CORPUS_START -->\n<div class="corpus-list">\n' + cards_block + '\n</div>\n<!-- CORPUS_END -->'
        else:
            pattern = r'<div class="corpus-list">.*?</div>'
            replacement = '<div class="corpus-list">\n' + cards_block + '\n</div>'
        updated_html = re.sub(pattern, replacement, html_content, count=1, flags=re.DOTALL)

        with open(html_path, "w", encoding="utf-8") as f:
            f.write(updated_html)
        print(f"Successfully updated {html_path} cards")

def update_en_cards():
    html_path = "index.html"
    sentences = [
        {
            "title": "Pangram & Benchmark",
            "english": "The quick brown fox jumps over the lazy dog.",
            "ipa": "[ðə kwɪk braʊn fɒks dʒʌmps ˈoʊvər ðə ˈleɪzi dɒɡ]",
            "aljamiado": "ذا كویك براون فاكس جمپس اوڤر ذا لیزی داگ.",
            "notes": "Voiced th (ذ), v (ڤ), nominal agreement, silent-e dropped."
        },
        {
            "title": "Literature & Drama",
            "english": "To be, or not to be, that is the question.",
            "ipa": "[tuː biː ɔːr nɒt tuː biː ðæt ɪz ðə ˈkwɛstʃən]",
            "aljamiado": "تو بہ، اور نات تو بہ، ذات إز ذا كوإسچن.",
            "notes": "Selective monosyllabic He (بہ), th (ث / ذ), ch (چ)."
        },
        {
            "title": "Famous Speech",
            "english": "I have a dream that one day this nation will rise up.",
            "ipa": "[aɪ hæv ə driːm ðæt wʌn deɪ ðɪs ˈneɪʃən wɪl raɪz ʌp]",
            "aljamiado": "ای هڤ ا دریم ذات وان دی ذس نیشن وِل رایز اپ.",
            "notes": "Diphthong ay (ای), voiced th (ذ), w (و), sh (ش)."
        },
        {
            "title": "Historical Document",
            "english": "We hold these truths to be self-evident, that all men are created equal.",
            "ipa": "[wiː hoʊld ðiːz truːðz tuː biː sɛlf ˈɛvɪdənt ðæt ɔːl mɛn ɑːr kriːˈeɪtɪd ˈiːkwəl]",
            "aljamiado": "وی هولد ذیز ثروثها تو بہ سلف-إڤدنت، ذات آل من آر كرییتد ایكول.",
            "notes": "Nominal plural -hā (ثروثها), past tense -ed (كرییتد), broad aw (آل)."
        },
        {
            "title": "Velar Nasal (Sağır Kāf ڭ vs Nūn-Gāf نگ)",
            "english": "I am writing a new writing system for English using Perso-Arabic script.",
            "ipa": "[aɪ æm ˈraɪtɪŋ ə njuː ˈraɪtɪŋ ˈsɪstəm fɔːr ˈɪŋɡlɪʃ ˈjuːzɪŋ ˈpɜːrʒoʊ ˈærəbɪk skrɪpt]",
            "aljamiado": "ای ام رایتڭ ا نیو رایتڭ سیستم فور إنگلش یوزڭ پرسو-اربیك سكریپت.",
            "notes": "Option A (Sağır Kāf ڭ): رایتڭ, یوزڭ. Option B (Nūn-Gāf نگ): رایتنگ, یوزنگ."
        },
        {
            "title": "Daily Conversation & Plurals",
            "english": "She bought three books, two laptops, and five new pens.",
            "ipa": "[ʃiː bɔːt θriː bʊks tuː ˈlæptɒps ænd faɪv njuː pɛnz]",
            "aljamiado": "شہ بات ثری بوكها، تو لپتاپها، اند فایل نیو پنها.",
            "notes": "Nominal plurals systematically take -hā (بوكها, لپتاپها, پنها)."
        },
        {
            "title": "Verbal vs Nominal Contrast",
            "english": "He speaks fast while reading many books.",
            "ipa": "[hiː spiːks fæst waɪl ˈriːdɪŋ ˈmɛni bʊks]",
            "aljamiado": "هی اسپیكس فاست وایل ریدڭ منی بوكها.",
            "notes": "Verbal agreement retains Sīn (اسپیكس) while nominal plural uses -hā (بوكها)."
        },
        {
            "title": "Past Tense Morphophonemics",
            "english": "She walked to the city and played music for her friends.",
            "ipa": "[ʃiː wɔːkt tuː ðə ˈsɪti ænd pleɪd ˈmjuːzɪk fɔːr hɜːr frɛndz]",
            "aljamiado": "شہ واكت تو ذا ستی اند پلاید میوزك فور هر فرندها.",
            "notes": "Surface past tense -t (واكت) vs -d (پلاید)."
        },
        {
            "title": "Song & Music",
            "english": "The king was singing a long song in the house.",
            "ipa": "[ðə kɪŋ wɒz ˈsɪŋɪŋ ə lɒŋ sɒŋ ɪn ðə haʊs]",
            "aljamiado": "ذا كڭ واز سڭڭ ا لاڭ ساڭ إن ذا هاوس.",
            "notes": "Sağır Kāf (كڭ, سڭڭ, لاڭ, ساڭ) compact velar nasals."
        },
        {
            "title": "Classic Proverb",
            "english": "Actions speak louder than words.",
            "ipa": "[ˈækʃənz spiːk ˈlaʊdər ðæn wɜːdz]",
            "aljamiado": "آكشنها اسپیك لاودر ذان وردها.",
            "notes": "Initial Alif Madd (آكشنها), plural -hā (آكشنها, وردها)."
        },
        {
            "title": "Classic Proverb",
            "english": "A journey of a thousand miles begins with a single step.",
            "ipa": "[ə ˈdʒɜːrni ɒv ə ˈθaʊzənd maɪlz bɪˈɡɪnz wɪð ə ˈsɪŋɡəl stɛp]",
            "aljamiado": "ا جرنی اوڤ ا ثاوزند مایلها بگینز وث ا سنگل ستپ.",
            "notes": "j (ج), v (ڤ), th (ث), plural -hā (مایلها), agreement (بگینز)."
        },
        {
            "title": "Poetry",
            "english": "Two roads diverged in a yellow wood, and I took the one less traveled by.",
            "ipa": "[tuː roʊdz daɪˈvɜːrdʒd ɪn ə ˈjɛloʊ wʊd ænd aɪ tʊk ðə wʌn lɛs ˈtrævəld baɪ]",
            "aljamiado": "تو رودها دایڤرجد إن ا یلو وود، اند ای توك ذا وان لس ترڤلد بای.",
            "notes": "Plural (رودها), past tense -d (دایڤرجد, ترڤلد), diphthong eye (ای, بای)."
        }
    ]

    cards_html = []
    for s in sentences:
        card = f'''    <div class="card">
      <div class="card-meta">{s["title"]}</div>
      <div class="english">{s["english"]}</div>
      <div class="ipa">{s["ipa"]}</div>
      <div class="perso-arabic ar aljamiado-nastaliq nastaliq-card-row">{s["aljamiado"]}</div>
      <div class="perso-arabic ar aljamiado-naskh naskh-card-row">{s["aljamiado"]}</div>
      <div class="notes">{s["notes"]}</div>
    </div>'''
        cards_html.append(card)

    cards_block = "\n\n".join(cards_html)

    if os.path.exists(html_path):
        with open(html_path, "r", encoding="utf-8") as f:
            html_content = f.read()

        if "<!-- CORPUS_START -->" in html_content and "<!-- CORPUS_END -->" in html_content:
            pattern = r'<!-- CORPUS_START -->.*?<!-- CORPUS_END -->'
            replacement = '<!-- CORPUS_START -->\n<div class="corpus-list">\n' + cards_block + '\n</div>\n<!-- CORPUS_END -->'
        else:
            pattern = r'<div class="corpus-list">.*?</div>'
            replacement = '<div class="corpus-list">\n' + cards_block + '\n</div>'
        updated_html = re.sub(pattern, replacement, html_content, count=1, flags=re.DOTALL)

        with open(html_path, "w", encoding="utf-8") as f:
            f.write(updated_html)
        print(f"Successfully updated {html_path} cards")

def build():
    convert_org_to_md("pt/curso.org", "pt/curso.md")
    convert_org_to_md("pt/index.org", "pt/index.md")
    convert_org_to_md("index.org", "index.md")
    update_pt_cards()
    update_en_cards()

if __name__ == "__main__":
    build()
