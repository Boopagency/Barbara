import math, os
P = '/tmp/claude-0/s/132654437464/scratchpad/check/project'
R = '/tmp/claude-0/s/132654437464/scratchpad/orig'
B = lambda n: '/_blob/' + n
ID = dict(
    cetim='f5b62a2219cb0ca14805c7f989c71125', xad_ameixa='10bb4cf0eb2807b98925875306cdb125', xad_verde='0bb717bd8caa6f4b6092490c6d5cbd27',
    b_retrato='cd73f085b88fd3cf6368fd540eda4a9b', b_jaleco='86485fa3e52bb94ab4458998fe575804',
    olhos_azuis='fad40aeedd8ab8876191862310ee7edc', gata_recorte='c535a104429dc76f611c7b0ba6af92ed', carinho='0e3edf8a65fe39d070dd08a4d3023f6c',
    cama_dupla='cb927c9ccfcb151ac21b29a6343bd2d9', areia_bola='a7fc713f2d4858496db7d60c1bb8a4d3', cao_sofa='d99360654b00128dadf8d249b1b4d41a',
    dois_gatos='9269f1498734237d470eb398f7ed4ef6', retrato_preto='a2627ddedd913924d728e6c74cfb188b', casaco='786701814589e6a57c084707e73d50a4',
    caminha_azul='926f6e3669c648da9787f5106b101ab2', pitbull='74d306fe20609e0e90da8fdb36ba73e0', caes_perfil='4b87e54f832079844a0b5345bdfd6eac',
    spitz='f6d753fe1e863943d2547d75c10b4aca',
    manta='7815f2e78ec9af337f9e31adaf1ace3e',
    quintal='35653cb6130be4312f73e66b7e10cfa0',
    vime='911e7494925e129a2e4f905d3742a5c7',
    escada='d2e12881deee92d4cefd2d764d9f06f2',
    pb='1ff708714b1586af58701ad5c86cb60c',
)
C = '<i class="bf-logo"></i><p class="by">by barbara f tatsch</p><p class="handle">//@barbarafonsecavet</p>'
CW = '<i class="bf-logo" style="color:#F7F0E4"></i><p class="by" style="color:#F7F0E4;text-shadow:0 1px 8px rgba(30,10,16,.5)">by barbara f tatsch</p><p class="handle">//@barbarafonsecavet</p>'
TX = '<i class="textura textura--cetim" style="background-image:url(/_blob/%s)"></i>' % ID['cetim']
TXE = '<i class="textura textura--escura" style="background-image:url(/_blob/%s)"></i>' % ID['cetim']
SB = '<div class="sombra-baixo" style="background:linear-gradient(0deg,rgba(40,15,24,.9) 0%,rgba(40,15,24,.5) 38%,rgba(40,15,24,0) 62%)"></div>'
ST = '<div class="sombra-topo" style="background:linear-gradient(180deg,rgba(40,15,24,.85) 0%,rgba(40,15,24,.45) 34%,rgba(40,15,24,0) 56%)"></div>'

def foto(i, pos='50% 50%'):
    return '<img class="foto" src="/_blob/%s" alt="" style="object-position:%s;">' % (ID[i], pos)

PLANE = ('<svg viewBox="0 0 24 24" aria-hidden="true" style="position:absolute;z-index:2;left:90px;top:330px;width:120px;height:120px" fill="none" '
         'stroke="%s" stroke-width="1.4" stroke-linejoin="round" stroke-linecap="round"><path d="M21.5 2.5 10.4 13.6"/><path d="M21.5 2.5 14.6 21.2l-4.2-7.6-7.7-4.3z"/></svg>')

def closer(bg, texto, palavra='envie'):
    escuro = bg in ('ameixa', 'vinho')
    cor = '#F7F0E4' if escuro else '#653A47'
    tx = TXE if escuro else TX
    return ('<section class="s %s">%s<p class="fundo-palavra borrado" aria-hidden="true" style="left:-40px;bottom:-40px;opacity:.08">%s</p>%s\n  %s\n  '
            '<p class="e8-texto" style="color:%s;font-size:84px;line-height:1.16">%s</p></section>') % (bg, tx, palavra, C, PLANE % cor, cor, texto)

def checklist(titulo, itens, top):
    li = ''.join('<div style="display:flex;gap:28px;align-items:flex-start;padding:24px 0;border-top:1.5px solid rgba(101,58,71,.18);font:400 40px/1.28 Poppins,sans-serif">'
                 '<i style="flex:none;width:42px;height:42px;margin-top:5px;border:3.5px solid #653A47;border-radius:11px;box-sizing:border-box"></i><span>%s</span></div>' % t for t in itens)
    return ('<div style="position:absolute;z-index:2;left:80px;right:80px;top:%dpx;box-sizing:border-box;padding:48px 56px 28px;border-radius:36px;background:#F7F0E4;color:#3B1E28;box-shadow:0 18px 40px rgba(30,10,16,.16)">'
            '<p style="margin:0 0 22px;font:600 54px/1.1 Poppins,sans-serif;color:#653A47">%s</p>%s</div>') % (top, titulo, li)

def board(nome, titulo, slides, helmet_extra=''):
    n = len(slides); w = 4440 if n > 1 else 1080
    rows = math.ceil(n / 4); h = rows * 1350 + (rows - 1) * 40
    corpo = '\n'.join('<!-- %d -->\n%s' % (i + 1, s) for i, s in enumerate(slides))
    html = ('<!doctype html>\n<html lang="pt-BR">\n<head>\n<meta charset="utf-8">\n<title>%s</title>\n<script src="./support.js"></script>\n'
            '<link rel="stylesheet" href="ds/barbara/components/bundle.css">\n<link rel="stylesheet" href="figma/estilo.css">\n</head>\n<body>\n<x-dc>\n<helmet>\n%s<style>body{margin:0}</style>\n</helmet>\n'
            '<div style="width: %dpx; height: %dpx; display: flex; flex-wrap: wrap; gap: 40px; align-content: flex-start">\n%s\n</div>\n</x-dc>\n'
            '<script type="text/x-dc" data-dc-script data-props=\'{"$preview":{"width":%d,"height":%d}}\'>\nclass Component extends DCLogic {\nrenderVals() { return {}; }\n}\n</script>\n</body>\n</html>\n') % (titulo, helmet_extra, w, h, corpo, w, h)
    open(os.path.join(P, nome + '.dc.html'), 'w').write(html)
    return n, h

SAVE = '<span class="etiqueta" style="position:absolute;z-index:3;left:80px;top:190px;background:#A0AD90">para salvar</span>'

# ---------------- Jaleco branco ----------------
jaleco = [
 '<section class="s foto-s">%s%s%s\n  <div class="capa-bloco" style="bottom:140px"><p class="gigante" style="font-size:124px;line-height:.95">Eu tenho síndrome do jaleco branco.</p><p class="sub-gigante">e isso mudou <b>o jeito que eu vacino</b></p></div></section>' % (foto('b_jaleco', '50% 18%'), SB, C),
 '<section class="s creme">%s<p class="fundo-palavra borrado" aria-hidden="true" style="left:-40px;bottom:-40px;opacity:.09">pressão</p>%s\n  <div class="miolo" style="gap:44px"><h2 class="titulo" style="text-align:left;font-size:100px">Quando eu vou ao médico, mesmo calma, <u>a minha pressão sobe</u>.</h2>\n  <p class="corpo">Vários médicos já me disseram que <b>é o jaleco</b>.</p></div></section>' % (TX, C),
 '<section class="s foto-s">%s%s%s\n  <div class="grupo-baixo"><div class="bf-tarja"><span>Então eu sei</span><span><b>como ele se sente</b></span></div>\n  <p class="texto-mini" style="font-size:42px">Orelha para trás, olho arregalado, corpo encolhido, rabo escondido. <b>Ele está com medo e tentando se proteger.</b></p></div></section>' % (foto('olhos_azuis', '50% 30%'), SB, C),
 '<section class="s vinho">%s<p class="fundo-palavra borrado" aria-hidden="true" style="left:-40px;top:600px;opacity:.08">calma</p>%s\n  <h2 class="e5-titulo" style="width:880px;font-size:100px">Na minha consulta, a luz fica baixa e toca música.</h2>\n  <img class="recorte" src="/_blob/%s" alt="" style="right:-30px;bottom:0;width:560px">\n  <p class="e5-texto" style="width:470px;font-size:50px">Se o gato quiser subir na mesa, <b>ele sobe</b>.</p></section>' % (TXE, C, ID['gata_recorte']),
 '<section class="s xadrez">%s\n  <div class="miolo"><div class="cartaz" style="transform:rotate(-1.5deg)"><h2 class="titulo" style="font-size:108px">E tem <u>petisco</u>.</h2>\n  <p class="corpo" style="text-align:center;margin-top:30px;font-size:46px">Muita gente me fala: “Doutora, não precisa, ela é de boa pra vacina.”</p>\n  <p class="fecho" style="text-align:center;margin-top:30px;color:#653A47">Eu sei. Mas eu quero.</p></div></div></section>' % C,
 '<section class="s azulejo azulejo--salvia" style="color:#3B1E28">%s\n  <div class="card-foto" style="height:740px;background-image:url(/_blob/%s);background-position:50%% 40%%"><div class="tarja-card"><div class="bf-tarja"><span>Enquanto ele come,</span><span><b>eu aplico</b></span></div></div></div>\n  <div class="bilhete" style="top:930px">E ele nem sente. Eu até brinco que a enfermeira podia me dar <b>um chocolate</b> quando é a minha vez.</div></section>' % (C, ID['pb']),
 '<section class="s ameixa">%s<p class="fundo-palavra borrado" aria-hidden="true" style="left:-40px;bottom:-40px;opacity:.1">tempo</p>%s\n  <div class="miolo" style="align-items:center;text-align:center;gap:44px"><p class="etiqueta">e se ele estiver apavorado?</p>\n  <p class="frase" style="font-size:84px">A vacina fica para <b>outro dia</b>.</p>\n  <p class="corpo" style="max-width:820px">Você não vai me ver segurando gato pelo cangote.</p></div></section>' % (TXE, C),
 '<section class="s salvia">%s%s%s\n  <h2 class="bloco titulo" style="top:290px;text-align:left;font-size:92px;color:#3B1E28">Antes da próxima consulta</h2>\n  %s</section>' % (TX, C, SAVE, checklist('Para ele chegar mais calmo', ['Deixe a caixa de transporte <b>aberta na sala</b> alguns dias antes, com um paninho com cheiro de casa.', 'No caminho, <b>cubra a caixa</b> com uma toalha.', 'Leve o <b>petisco preferido</b> dele.'], 560)),
 '<section class="s foto-s"><div class="vaga vaga--escura" style="inset:0;align-items:center;padding:0 110px"><span>[FOTO: o certificado de coragem novo]</span></div>%s%s\n  <div class="grupo-topo"><div class="bf-tarja bf-tarja--salvia"><span>No fim, todo paciente ganha</span><span><b>um certificado de coragem</b> 🏅</span></div></div></section>' % (ST, C),
 closer('vinho', 'Mande para quem tem <b>um bicho que treme no veterinário</b>.', 'coragem'),
]

# ---------------- Pós-vacina ----------------
pos = [
 '<section class="s foto-s"><div class="faixas"><img src="/_blob/d99360654b00128dadf8d249b1b4d41a" alt="" style="object-position:50% 42%;"><img src="/_blob/fa3c2581501d2f0224e7a0b94bde10bf" alt="" style="object-position:50% 45%;"><img src="/_blob/71fabb4b9fee14e9584ae30d070cc43f" alt="" style="object-position:50% 40%;"></div>' + C +
 '\n  <div class="vidro" style="left:80px;right:80px;top:300px;display:flex;flex-direction:column;align-items:flex-start;gap:26px"><p class="gigante gigante--escuro" style="font-size:78px;line-height:1.02">Sabe quando você toma a vacina da gripe e fica meio molenga no dia seguinte?</p><p class="corpo" style="font-size:42px;color:#3B1E28">Com ele pode ser parecido. <b>O que é normal depois da vacina:</b></p></div></section>',
 '<section class="s creme">%s<p class="fundo-palavra borrado" aria-hidden="true" style="left:-40px;bottom:-40px;opacity:.09">calma</p>%s\n  <div class="redondo-foto moldura-foto" style="background-image:url(/_blob/466b5a2f6eb9e50e6d44965274a5e2fa);background-position:50%% 55%%;left:330px;top:170px;width:420px;height:420px;border-radius:50%%"></div>\n  <div class="bloco centro" style="top:640px;display:flex;flex-direction:column;align-items:center;gap:28px"><h2 class="titulo">Ficar <u>quietinho</u></h2>\n  <p class="corpo" style="max-width:860px;font-size:48px">Nas primeiras 24 a 48 horas ele pode dormir mais e <b>comer um pouco menos</b>.</p>\n  <p class="fecho" style="font-size:50px;max-width:860px">É o corpo dele montando a proteção, e passa sozinho.</p></div></section>' % (TX, C),
 '<section class="s foto-s"><img class="foto" src="/_blob/0e3edf8a65fe39d070dd08a4d3023f6c" alt="" style="object-position:50% 75%;"><div class="sombra-topo" style="background:linear-gradient(180deg,rgba(40,15,24,0.6) 0%,rgba(40,15,24,.45) 34%,rgba(40,15,24,0) 56%)"></div>' + C +
 '\n  <div class="grupo-topo"><div class="bf-tarja"><span>Um <b>carocinho</b> no local</span></div>\n  <p class="texto-mini" style="font-size:42px;max-width:900px">Pode aparecer onde a vacina foi aplicada, sensível ao toque. <b>Ele costuma diminuir</b> em alguns dias ou semanas.</p></div></section>',
 '<section class="s creme">%s<div class="redondo-foto" style="background-image:url(/_blob/de50491576be3ebd39ef1387b96a9745);background-position:50%% 60%%;left:0;top:0;width:1080px;height:720px"></div>%s\n  <h2 class="bloco titulo" style="top:790px;text-align:left;font-size:104px">Doeu no local?</h2>\n  <p class="bloco corpo justo" style="top:930px;font-size:52px">Uma <b>compressa morna</b> ajuda. Massagear, não.</p></section>' % (TX, CW),
 '<section class="s" style="background:#F4EFE6 url(/_blob/%s) center/cover">%s\n  <div class="miolo" style="align-items:center"><div class="cartaz" style="transform:rotate(1.5deg)"><h2 class="titulo" style="font-size:96px">Nas <u>48 horas</u> seguintes</h2>\n  <p class="corpo" style="text-align:center;margin-top:30px">Sem banho e sem brincadeira muito agitada. <b>Água fresca e comida normal.</b></p></div></div></section>' % (ID['xad_ameixa'], C),
 '<section class="s foto-s"><img class="foto" src="/_blob/fad40aeedd8ab8876191862310ee7edc" alt="" style="object-position:50% 28%;">' + C +
 '\n  <div class="vidro vidro--escuro" style="left:70px;right:70px;bottom:130px"><h2 class="titulo" style="text-align:left;font-size:96px;color:#F7F0E4">Isso já não é normal:</h2>\n  <p class="corpo" style="margin-top:22px;font-size:46px;color:#F7F0E4">inchaço no rosto, no focinho ou no pescoço, <b>placas pelo corpo</b>, coceira forte ou <b>dificuldade para respirar</b>.</p></div></section>',
 '<section class="s" style="background:#3D101E;overflow:hidden"><img class="fundo-escuro" src="/_blob/86485fa3e52bb94ab4458998fe575804" alt="" style="object-position:50% 30%;">' + C +
 '\n  <h2 class="e7-titulo">É raro.</h2>\n  <img class="e7-quadro" src="/_blob/86485fa3e52bb94ab4458998fe575804" alt="Barbara de jaleco" style="object-position:50% 22%;">\n  <p class="e7-texto">Se acontecer, <b>me chame e vá ao hospital veterinário 24 horas mais próximo</b>. Não espere passar.</p></section>',
]
def cardlist(left, top, w, h, titulo, itens, escuro):
    bg, fg, ln = ('#653A47', '#F7F0E4', 'rgba(247,240,228,.25)') if escuro else ('#F7F0E4', '#3B1E28', 'rgba(101,58,71,.2)')
    li = ''.join('<li style="padding:12px 0;border-top:1.5px solid %s">%s</li>' % (ln, t) for t in itens)
    return ('<div style="position:absolute;z-index:2;left:%dpx;top:%dpx;width:%dpx;height:%dpx;box-sizing:border-box;padding:36px 36px;border-radius:32px;background:%s;color:%s">'
            '<p style="margin:0 0 16px;font:600 50px/1 Poppins,sans-serif">%s</p><ul style="margin:0;padding:0;list-style:none;font:400 34px/1.2 Poppins,sans-serif">%s</ul></div>') % (left, top, w, h, bg, fg, titulo, li)
pos.append('<section class="s salvia">%s%s\n  <h2 class="bloco titulo" style="top:190px;text-align:left;font-size:80px;color:#3B1E28">Para lembrar na próxima vacina</h2>\n  %s\n  %s\n  '
           '<div class="vaga" style="left:640px;top:440px;width:360px;height:740px;border-radius:44px;font-size:28px;padding:40px"><span>[PRINT: o resumo que ela manda no WhatsApp depois da vacina, sem nome do paciente]</span></div></section>'
           % (TX, C, cardlist(80, 440, 530, 355, 'Normal', ['Dormir mais', 'Comer um pouco menos', 'Um <b>carocinho</b> no local', 'Dor no local'], False),
              cardlist(80, 825, 530, 355, 'Me chame', ['Inchaço no rosto ou no focinho', '<b>Placas</b> pelo corpo', 'Coceira forte', 'Dificuldade para respirar'], True)))
pos.append(closer('ameixa', 'Mande para quem <b>acabou de pegar um filhote</b>.', 'filhote'))

# ---------------- Frutas ----------------
def opt(letra, txt):
    return ('<div style="display:flex;align-items:center;gap:26px;padding:34px 36px;border-radius:32px;background:#F7F0E4;box-shadow:0 12px 30px rgba(30,10,16,.12)">'
            '<b style="flex:none;display:grid;place-items:center;width:74px;height:74px;border-radius:50%%;background:#653A47;color:#F7F0E4;font:600 40px/1 Poppins,sans-serif">%s</b>'
            '<span style="font:600 54px/1 Poppins,sans-serif;color:#3B1E28">%s</span></div>') % (letra, txt)
chip = lambda t, r: '<span style="padding:12px 30px 16px;border-radius:60px;background:#F7F0E4;color:#653A47;font:600 42px/1 Poppins,sans-serif;transform:rotate(%sdeg)">%s</span>' % (r, t)
chip_x = lambda t, r: '<span style="padding:12px 30px 16px;border-radius:60px;background:#A0AD90;color:#3B1E28;font:600 42px/1 Poppins,sans-serif;text-decoration:line-through;text-decoration-thickness:4px;transform:rotate(%sdeg)">%s</span>' % (r, t)
rots = [-2, 1.5, -1, 2.5, 0, -2.5, 1, -2, 1.5, -1, 2, 0, -2.5, 1]
pode = ['maçã', 'pera', 'pêssego', 'banana', 'manga', 'melancia', 'melão', 'morango', 'mirtilo', 'framboesa', 'laranja (só a polpa)', 'abacaxi', 'abóbora cozida', 'pepino']
frutas = [
 '<section class="s foto-s"><img class="foto" src="/_blob/b87ef1f8326157199037cf3d2f45518d" alt="" style="object-position:50% 35%;">' + C +
 '\n  <div class="vidro" style="left:70px;right:70px;bottom:130px;display:flex;flex-direction:column;align-items:flex-start;gap:16px"><span class="etiqueta">[chute antes de deslizar]</span><p class="gigante gigante--escuro" style="font-size:104px">Ele te olha comendo melancia.</p><p class="sub-gigante sub-gigante--escuro">Dá para <b>dividir um pedaço</b>? 🍉</p></div></section>',
 '<section class="s creme">%s%s\n  <div class="miolo" style="gap:40px"><p class="etiqueta" style="align-self:flex-start;background:#A0AD90">chute</p><h2 class="titulo" style="text-align:left;font-size:100px">Qual destas ele <u>não pode</u>?</h2>\n  <div style="display:grid;grid-template-columns:1fr 1fr;gap:28px">%s%s%s%s</div></div></section>' % (TX, C, opt('A', 'Maçã'), opt('B', 'Banana'), opt('C', 'Uva'), opt('D', 'Melancia')),
 '<section class="s vinho">%s<p class="fundo-palavra borrado" aria-hidden="true" style="left:-40px;bottom:-40px;opacity:.07">uva</p>%s\n  <div class="miolo" style="align-items:flex-start;gap:34px"><p class="gigante" style="font-size:250px;line-height:.85;text-shadow:none">A uva.</p><p class="gigante" style="font-size:90px;line-height:1;text-shadow:none">E a uva-passa também.</p>\n  <p class="corpo" style="color:#F7F0E4;font-size:46px">Ela pode machucar o rim do cachorro, e ninguém sabe qual quantidade é segura. <b>As outras três podem.</b></p></div></section>' % (TXE, C),
 '<section class="s" style="background:#3D101E;overflow:hidden"><img class="fundo-escuro" src="/_blob/%s" alt="" style="object-position:50%% 30%%;">%s\n  <h2 class="e7-titulo" style="font-size:92px">No consultório,</h2>\n  <img class="e7-quadro" src="/_blob/%s" alt="Barbara" style="object-position:50%% 18%%;">\n  <p class="e7-texto">o que eu mais vejo com fruta é <b>o pedaço grande, todo dia</b>. A ração já dá tudo o que ele precisa, e fruta tem açúcar.</p></section>' % (ID['b_retrato'], C, ID['b_retrato']),
 '<section class="s vinho">%s%s\n  <div class="redondo-foto redondo" style="background-image:url(/_blob/4b87e54f832079844a0b5345bdfd6eac);background-position:45%% 40%%;left:80px;top:180px;width:450px;height:560px"></div>\n  <div class="redondo-foto redondo" style="background-image:url(/_blob/46a4d0863ea956cd178945dfb073de1a);background-position:50%% 45%%;left:550px;top:230px;width:450px;height:560px"></div>\n  <div class="bloco centro" style="top:850px;display:flex;flex-direction:column;align-items:center;gap:22px"><div class="bf-tarja bf-tarja--salvia"><span><b>O preparo é o que mais importa</b></span></div>\n  <p class="corpo" style="font-size:42px">Tire <b>caroço, semente e casca dura</b>. A semente da maçã e o caroço do pêssego e da manga ficam sempre de fora.</p></div></section>' % (TXE, C),
 '<section class="s azulejo azulejo--salvia" style="color:#3B1E28">%s\n  <div class="card-foto" style="height:740px;background-image:url(/_blob/2c20dbac587c30bc1e79d0d7f7b3aecd);background-position:50%% 45%%"><div class="tarja-card"><div class="bf-tarja"><span><b>Melancia</b> 🍉</span></div></div></div>\n  <div class="bilhete" style="top:920px">É quase toda água e ajuda no calor. Se ele está acima do peso, <b>o pepino é ótimo</b>: quase não tem caloria.</div></section>' % C,
 '<section class="s foto-s"><img class="foto" src="/_blob/a53382290bf01f8b3f0774def3e9cdb3" alt="" style="object-position:50% 40%;"><div class="sombra-topo" style="background:linear-gradient(180deg,rgba(40,15,24,0.8) 0%,rgba(40,15,24,.45) 34%,rgba(40,15,24,0) 56%)"></div>' + SB + C +
 '\n  <div class="grupo-topo"><div class="bf-tarja bf-tarja--salvia"><span><b>Abóbora cozida</b></span></div></div>\n  <div class="texto-pe"><p class="texto-foto" style="font-size:50px;text-align:center">Ajuda tanto no intestino solto quanto no preso. <b>Crua, não.</b></p></div></section>',
 '<section class="s vinho">%s%s\n  <div class="bloco" style="top:180px;display:flex;flex-direction:column;align-items:center;gap:34px;text-align:center"><span class="etiqueta" style="background:#A0AD90">para salvar</span>\n  <p class="corpo" style="color:#F7F0E4;font-size:46px">Pode, <b>sem caroço, semente e casca dura</b>:</p>\n  <div style="display:flex;flex-wrap:wrap;justify-content:center;gap:20px 16px">%s</div>\n  <p class="corpo" style="color:#F7F0E4;font-size:46px;margin-top:10px">Fica de fora:</p>\n  <div style="display:flex;justify-content:center;gap:18px">%s%s</div></div></section>' % (TXE, C, ''.join(chip(t, r) for t, r in zip(pode, rots)), chip_x('uva', -1.5), chip_x('uva-passa', 2)),
 closer('creme', 'Mande para quem <b>divide a fruta com ele no sofá</b>.', 'sofá'),
]

# ---------------- Levo ele ou deixo em casa ----------------
levo = [
 '<section class="s foto-s">%s%s%s\n  <div class="capa-bloco" style="bottom:140px"><p class="gigante" style="font-size:132px;line-height:.95">Com 33 gatos em casa, como eu viajo?</p><p class="sub-gigante">e o que eu digo para quem pergunta <b>se leva ou deixa</b></p></div></section>' % (foto('b_retrato', '50% 20%'), SB, C),
 '<section class="s" style="background:#3D101E;overflow:hidden"><img class="fundo-escuro" src="/_blob/%s" alt="" style="object-position:50%% 30%%;">%s\n  <h2 class="e7-titulo" style="font-size:96px">Aqui em casa,</h2>\n  <img class="e7-quadro" src="/_blob/%s" alt="Barbara" style="object-position:50%% 22%%;">\n  <p class="e7-texto">[CONFIRMAR COM A BARBARA: como ela resolve quando viaja, em uma ou duas frases]</p></section>' % (ID['b_jaleco'], C, ID['b_jaleco']),
 '<section class="s creme">%s<div class="redondo-foto" style="background-image:url(/_blob/%s);background-position:50%% 45%%;left:0;top:0;width:1080px;height:640px"></div>%s\n  <h2 class="bloco titulo" style="top:700px;text-align:left;font-size:84px">Gato, na maioria das vezes, <u>prefere ficar</u>.</h2>\n  <p class="bloco corpo" style="top:920px;font-size:40px">A casa é o território dele, e trocar de lugar costuma estressar mais do que alguns dias sem você. <b>Alguém de confiança passando todo dia resolve.</b></p></section>' % (TX, ID['manta'], CW),
 '<section class="s foto-s">%s%s%s\n  <div class="grupo-baixo"><div class="bf-tarja"><span>Cachorro sente mais falta</span><span><b>de você do que da casa</b></span></div>\n  <p class="texto-mini" style="font-size:44px">Se ele gosta de andar de carro, <b>levar pode ser a melhor escolha</b>.</p></div></section>' % (foto('areia_bola', '40% 50%'), SB, C),
 '<section class="s xadrez--salvia">%s\n  <div class="miolo"><div class="cartaz" style="transform:rotate(1.5deg);text-align:left"><h2 class="titulo" style="font-size:100px;text-align:center">Se ele vai <u>de carro</u></h2>\n  <p class="corpo" style="margin-top:34px;font-size:44px">Caixa de transporte ou cinto próprio para pet.</p><p class="corpo" style="margin-top:14px;font-size:44px">Parada a cada 2 ou 3 horas, com água.</p><p class="corpo" style="margin-top:14px;font-size:44px"><b>Nunca sozinho no carro parado</b>, nem por 5 minutos.</p></div></div></section>' % C,
 '<section class="s vinho">%s<p class="fundo-palavra borrado" aria-hidden="true" style="left:-30px;top:560px;opacity:.08">praia</p>%s\n  <h2 class="e5-titulo" style="width:900px;font-size:120px">Vai para o litoral?</h2>\n  <p class="e5-texto" style="width:900px;font-size:50px">Lá tem mais do mosquito que passa <b>o verme do coração</b>. Dá para prevenir, e a conversa com o veterinário é antes de ir.</p></section>' % (TXE, C),
 '<section class="s azulejo" style="color:#3B1E28">%s\n  <div class="card-foto" style="height:700px;background-image:url(/_blob/%s);background-position:50%% 55%%"><div class="tarja-card"><div class="bf-tarja"><span><b>Hotelzinho</b></span></div></div></div>\n  <div class="bilhete" style="top:880px">Visite antes, veja onde ele vai dormir e pergunte quais vacinas exigem. <b>Hotel que não pede vacina em dia merece desconfiança.</b></div></section>' % (C, ID['quintal']),
 '<section class="s salvia">%s%s%s\n  <h2 class="bloco titulo" style="top:290px;text-align:left;font-size:92px;color:#3B1E28">Em qualquer escolha</h2>\n  %s</section>' % (TX, C, SAVE, checklist('Antes de viajar', ['Carteira de vacina <b>em dia</b>', 'Coleira com <b>o seu telefone</b>', 'Uma foto recente dele <b>no celular</b>', 'Se ele ficar com alguém: a ração, a quantidade, os horários e <b>o telefone do veterinário</b>, por escrito'], 560)),
 closer('ameixa', 'Mande para quem <b>vai viajar e ainda não decidiu</b>.', 'mala'),
]

# ---------------- Fogos ----------------
fogos = [
 '<section class="s foto-s">%s%s%s\n  <div class="capa-bloco" style="bottom:140px"><p class="gigante" style="font-size:96px;line-height:1">Se eu fizer carinho quando ele está com medo dos fogos,</p><p class="gigante" style="font-size:150px;color:#D9C2C6">eu pioro?</p></div></section>' % (foto('retrato_preto', '30% 40%'), SB, C),
 '<section class="s" style="background:#3D101E;overflow:hidden"><img class="fundo-escuro" src="/_blob/%s" alt="" style="object-position:50%% 30%%;">%s\n  <h2 class="e7-titulo" style="font-size:88px">Eu vejo de outro jeito.</h2>\n  <img class="e7-quadro" src="/_blob/%s" alt="Barbara" style="object-position:50%% 18%%;">\n  <p class="e7-texto">Muita gente ouviu que o carinho “reforça o medo”. Mas <b>medo é emoção</b>, e acolher não ensina ele a ter mais medo.</p></section>' % (ID['b_retrato'], C, ID['b_retrato']),
 '<section class="s foto-s">%s%s%s\n  <div class="grupo-baixo"><div class="bf-tarja bf-tarja--salvia"><span><b>Pode ficar perto</b></span></div>\n  <p class="texto-mini" style="font-size:44px">Falar baixinho e fazer carinho, se ele procurar. <b>O que ajuda é você estar calmo.</b> Se você fica agitado junto, ele percebe.</p></div></section>' % (foto('carinho', '50% 60%'), SB, C),
 '<section class="s xadrez">%s\n  <div class="miolo"><div class="cartaz" style="transform:rotate(-1.5deg)"><h2 class="titulo" style="font-size:96px">Como saber que é <u>medo</u></h2>\n  <p class="corpo" style="text-align:center;margin-top:30px;font-size:46px">Tremor, ofegar sem ter corrido, se esconder, babar, tentar fugir, recusar comida.</p>\n  <p class="fecho" style="text-align:center;margin-top:26px;font-size:48px;color:#653A47">No gato: sumir debaixo da cama por horas.</p></div></div></section>' % C,
 '<section class="s creme">%s<div class="redondo-foto" style="background-image:url(/_blob/%s);background-position:50%% 50%%;left:0;top:0;width:1080px;height:640px"></div>%s\n  <h2 class="bloco titulo" style="top:700px;text-align:left;font-size:84px">Antes da meia-noite</h2>\n  <p class="bloco corpo" style="top:920px;font-size:42px">Escolha um cantinho longe da rua, com a caminha, um pano com o seu cheiro e água. <b>Se ele preferir outro esconderijo, deixe.</b></p></section>' % (TX, ID['vime'], CW),
 '<section class="s creme">%s<div class="redondo-foto" style="background-image:url(/_blob/%s);background-position:50%% 22%%;left:0;top:0;width:1080px;height:640px"></div>%s\n  <h2 class="bloco titulo" style="top:700px;text-align:left;font-size:84px">Aqui em casa, na virada,</h2>\n  <p class="bloco corpo" style="top:920px;font-size:42px">[CONFIRMAR COM A BARBARA: o que ela faz com os gatos dela na virada]</p></section>' % (TX, ID['b_jaleco'], CW),
 '<section class="s vinho">%s<p class="fundo-palavra borrado" aria-hidden="true" style="left:-40px;top:620px;opacity:.08">estouro</p>%s\n  <h2 class="e5-titulo" style="width:900px;font-size:120px">Feche janelas e cortinas.</h2>\n  <p class="e5-texto" style="width:880px;font-size:52px">Ligue a TV ou uma música em volume normal, para <b>abafar o estouro</b> lá fora.</p></section>' % (TXE, C),
 '<section class="s salvia">%s%s%s\n  <h2 class="bloco titulo" style="top:290px;text-align:left;font-size:84px;color:#3B1E28">Na virada, muitos animais fogem assustados</h2>\n  %s</section>' % (TX, C, SAVE, checklist('Antes da virada', ['Coleira com plaquinha e <b>o seu telefone</b>, mesmo para quem nunca sai', 'Cachorro passeia <b>cedo, de dia</b>', 'Portão <b>fechado</b>'], 600)),
 '<section class="s ameixa">%s<p class="fundo-palavra borrado" aria-hidden="true" style="left:-40px;bottom:-40px;opacity:.1">receita</p>%s\n  <div class="miolo" style="align-items:center;text-align:center;gap:44px"><p class="etiqueta">alguns precisam de mais ajuda</p>\n  <p class="frase" style="font-size:80px">Remédio, <b>só com receita</b> e testado antes.</p>\n  <p class="corpo" style="max-width:820px">Nunca por indicação de amigo ou da internet.</p></div></section>' % (TXE, C),
 closer('creme', 'Mande para quem <b>vai passar a virada com um bicho medroso</b>.', 'virada'),
]

# ---------------- V3, V4 ou V5 ----------------
dot = lambda on: '<i style="width:50px;height:50px;border-radius:50%%;%s"></i>' % ('background:#F7F0E4' if on else 'border:3px solid rgba(247,240,228,.35);box-sizing:border-box')
combo = ''.join('<div style="display:flex;align-items:center;gap:30px"><b style="width:130px;font:600 64px/1 Poppins,sans-serif;color:#D9C2C6">%s</b><div style="display:flex;gap:18px">%s</div></div>' % (v, ''.join(dot(i < k) for i in range(5))) for v, k in (('V3', 3), ('V4', 4), ('V5', 5)))
v3 = open(os.path.join(R, 'dez-08-vacinas-do-gato.dc.html')).read()
import re
secs = re.findall(r'<section.*?</section>', v3, re.S)
capa = secs[0].replace('[as vacinas do gato]', '[depende da vida que ele leva]').replace('<p class="gigante gigante--escuro" style="font-size:140px">V3, V4 ou V5?</p><p class="corpo" style="font-size:44px">Muda <b>o que cada uma protege</b>.</p>',
       '<p class="gigante gigante--escuro" style="font-size:136px">V3, V4 ou V5:</p><p class="sub-gigante sub-gigante--escuro" style="font-size:60px">qual o seu gato <b>precisa</b>?</p>')
assert capa != secs[0]
v5 = secs[3].replace('a leucemia felina.</p>', 'a leucemia felina.</p>\n  <p class="fecho" style="font-size:40px;color:#3B1E28;font-weight:400">Tem um post sobre a FeLV aqui no perfil.</p>')
assert v5 != secs[3]
cal = secs[4].replace('<b>Duas doses</b> com 21 a 28 dias de intervalo. E a antirrábica <b>a partir dos 4 meses</b>.', 'São <b>duas doses</b>, com 21 a 28 dias entre elas. A antirrábica entra <b>a partir dos 4 meses</b>.')
assert cal != secs[4]
tab = secs[5].replace('<h2 class="bloco titulo" style="top:200px;', SAVE + '<h2 class="bloco titulo" style="top:290px;').replace('style="top:500px;display:grid', 'style="top:560px;display:grid')
assert tab != secs[5]
vacinas = [capa,
 '<section class="s ameixa">%s%s\n  <div class="miolo" style="gap:44px"><p class="frase" style="font-size:96px">Pense num <b>combo</b>.</p>\n  <p class="corpo" style="color:#F7F0E4">Cada número a mais soma <b>uma proteção</b> à anterior.</p>\n  <div style="display:flex;flex-direction:column;gap:30px;margin-top:20px">%s</div></div></section>' % (TXE, C, combo),
 secs[1], secs[2], v5,
 '<section class="s" style="background:#3D101E;overflow:hidden"><img class="fundo-escuro" src="/_blob/%s" alt="" style="object-position:50%% 30%%;">%s\n  <h2 class="e7-titulo" style="font-size:96px">Para escolher,</h2>\n  <img class="e7-quadro" src="/_blob/%s" alt="Barbara" style="object-position:50%% 22%%;">\n  <p class="e7-texto">eu olho para a vida do gato: <b>se ele sai de casa</b>, se convive com outros gatos, se vai chegar gato novo.</p></section>' % (ID['b_jaleco'], C, ID['b_jaleco']),
 cal, tab, closer('salvia', 'Mande para quem <b>acabou de adotar um gato</b>.', 'gato')]

# ---------------- Rótulo ----------------
rot = open(os.path.join(R, 'dez-05-rotulo-da-racao.dc.html')).read()
rs = re.findall(r'<section.*?</section>', rot, re.S)
barras = ''.join('<div style="display:flex;align-items:center;gap:24px"><b style="width:80px;font:600 44px/1 Poppins,sans-serif;color:#D9C2C6">%dº</b><i style="height:62px;width:%dpx;border-radius:31px;background:%s"></i></div>' % (i + 1, w, c)
                 for i, (w, c) in enumerate([(760, '#F7F0E4'), (600, '#E8D9D3'), (450, '#D9C2C6'), (320, '#BFA3AA'), (200, '#A0AD90')]))
def troca_card(rot_, bg, fg, titulo, itens, risca):
    li = ''.join('<p style="margin:12px 0 0;font:%s 48px/1.2 Poppins,sans-serif;%s">%s</p>' % ('600' if not risca else '400', 'text-decoration:line-through;text-decoration-thickness:4px;opacity:.85' if risca else '', t) for t in itens)
    return ('<div style="box-sizing:border-box;width:100%%;padding:40px 52px;border-radius:36px;background:%s;color:%s;transform:rotate(%sdeg);box-shadow:0 18px 40px rgba(30,10,16,.18)">'
            '<p style="margin:0;font:300 38px/1 Poppins,sans-serif;letter-spacing:.02em">%s</p>%s</div>') % (bg, fg, rot_, titulo, li)
rotulo = [
 '<section class="s foto-s">%s<div class="sombra-baixo" style="background:linear-gradient(0deg,rgba(40,15,24,0.9) 0%%,rgba(40,15,24,.5) 36%%,rgba(40,15,24,0) 60%%)"></div>%s\n  <div class="capa-bloco" style="bottom:130px"><p class="gigante" style="font-size:112px">“Doutora, eu dou uma ração boa.”</p><span class="etiqueta">[será que é super premium mesmo?]</span><p class="sub-gigante" style="font-size:44px">Vamos <b>virar o saco</b>.</p></div></section>' % (foto('spitz', '30% 50%'), C),
 '<section class="s creme">%s<i class="pata" style="left:-130px;bottom:120px;width:380px;height:380px;transform:rotate(-16deg)"></i>%s\n  <img class="recorte" src="/_blob/%s" alt="" style="right:-40px;bottom:0;width:560px">\n  <div class="miolo" style="right:520px;justify-content:flex-start;top:330px;gap:34px"><h2 class="titulo" style="text-align:left;font-size:96px">Eu escuto muito isso</h2>\n  <p class="corpo" style="font-size:44px">principalmente de tutor de pitbull que quer <b>o cachorro forte</b>.</p>\n  <p class="fecho" style="font-size:48px;color:#653A47">A resposta está no verso do saco.</p></div></section>' % (TX, C, ID['pitbull']),
 '<section class="s vinho">%s%s\n  <h2 class="e5-titulo" style="width:900px;font-size:92px">A lista vem em <u style="text-decoration-thickness:6px;text-underline-offset:12px">ordem de quantidade</u>.</h2>\n  <div style="position:absolute;z-index:2;left:80px;top:500px;display:flex;flex-direction:column;gap:22px">%s</div>\n  <p class="e5-texto" style="width:900px;font-size:50px">O primeiro da lista é o que <b>mais tem</b> ali dentro.</p></section>' % (TXE, C, barras),
 '<section class="s creme">%s<i class="pata" style="right:-120px;bottom:120px;width:420px;height:420px;transform:rotate(-14deg)"></i>%s\n  <div class="miolo" style="gap:40px"><h2 class="titulo" style="text-align:left">A proteína</h2>\n  <p class="corpo" style="max-width:880px">O bom é ver <b>o nome do animal</b>: carne, frango, salmão.</p>\n  <p class="fecho" style="max-width:880px;font-size:52px;color:#653A47">“Farinha de vísceras e ossos” é como linguiça: você não sabe o que foi moído ali.</p></div></section>' % (TX, C),
 '<section class="s" style="background:#F4EFE6 url(/_blob/%s) center/cover">%s\n  <div class="miolo" style="align-items:center"><div class="cartaz" style="transform:rotate(-1.5deg)"><h2 class="titulo" style="font-size:100px">A gordura</h2>\n  <p class="corpo" style="text-align:center;margin-top:24px;font-size:46px">Gordura de frango, <b>óleo de peixe</b> ou de salmão.</p>\n  <p class="corpo" style="text-align:center;margin-top:24px;font-size:46px">“Gordura animal” sem dizer de qual animal é como <b>um perfume que só diz “fragrância”</b> na caixa.</p></div></div></section>' % (ID['xad_ameixa'], C),
 '<section class="s salvia">%s%s<span class="etiqueta" style="position:absolute;z-index:3;left:80px;top:190px;background:#F7F0E4">troque isso por isso</span>\n  <h2 class="bloco titulo" style="top:290px;text-align:left;font-size:100px;color:#3B1E28">O conservante</h2>\n  <div style="position:absolute;z-index:2;left:80px;right:80px;top:470px;display:flex;flex-direction:column;align-items:center;gap:26px">%s<svg viewBox="0 0 24 24" width="84" height="84" fill="none" stroke="#3B1E28" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 4v16M5 13l7 7 7-7"/></svg>%s</div></section>'
   % (TX, C, troca_card(-1, '#653A47', '#F7F0E4', 'troque', ['BHA, BHT ou etoxiquina'], True), troca_card(1, '#F7F0E4', '#3B1E28', 'por', ['Vitamina E (aparece como tocoferóis)', 'Vitamina C'], False)),
 '<section class="s foto-s">%s%s%s\n  <div class="grupo-baixo"><div class="bf-tarja"><span><b>O carboidrato</b></span></div>\n  <p class="texto-mini" style="font-size:44px">Arroz, batata-doce, ervilha e aveia são bem digeridos. <b>Muito milho, trigo e soja</b> podem causar alergia em alguns cães.</p></div></section>' % (foto('escada', '50% 60%'), SB, C),
 rs[6],
 '<section class="s ameixa">%s<p class="fundo-palavra borrado" aria-hidden="true" style="left:-40px;bottom:-40px;opacity:.1">rótulo</p>%s\n  <div class="miolo" style="align-items:center;text-align:center;gap:44px"><p class="etiqueta">a regra que resume</p>\n  <p class="frase" style="font-size:88px">Quanto mais <b>vago</b> o rótulo, mais desconfiança.</p></div></section>' % (TXE, C),
 rs[8],
]
assert 'Quanto de proteína' in rs[6] and 'guia de ração' in rs[8]

# ---------------- Ceia ----------------
ceia_src = open(os.path.join(R, 'carrossel-ceia-de-natal.dc.html')).read()
cs = re.findall(r'<section.*?</section>', ceia_src, re.S)
helm = re.search(r'<helmet>\n(.*?)<style>', ceia_src, re.S).group(1)
def rep(s, a, b):
    assert a in s, a
    return s.replace(a, b)
c2 = rep(cs[1], '<p class="gigante" style="font-size:128px;line-height:.95;text-shadow:none">Desde que seja o <u style="text-decoration-thickness:8px;text-underline-offset:14px">pedacinho certo</u>.</p>',
         '<p class="gigante" style="font-size:84px;line-height:1.02;text-shadow:none">Eu também sou tutora, e na minha ceia <u style="text-decoration-thickness:6px;text-underline-offset:12px">eles ganham o deles</u>.</p><p class="corpo" style="color:#F7F0E4;font-size:50px">Só precisa ser <b>o pedacinho certo</b>.</p>')
c3 = rep(cs[2], 'pro prato dele:', 'para o prato dele:')
c5 = rep(cs[4], 'e pra cão e gato fazem mal', 'e, para cão e gato, fazem mal')
c6 = rep(cs[5], 'podem virar uma <b>inflamação no pâncreas</b> que dói bastante.', 'podem <b>inflamar o pâncreas</b>, e isso dói bastante.')
c8 = rep(rep(cs[7], 'O risco maior quase nunca é você.', 'O risco maior costuma ser a visita.'), 'É a visita que acha que um pedacinho não faz mal, e <b>o saco de lixo cheio de osso</b> no fim da noite.', 'Aquela que acha que um pedacinho não faz mal. E <b>o saco de lixo cheio de osso</b> no fim da noite.')
c9 = rep(rep(rep(cs[8], '[FOTO: a Barbara montando um potinho só do bicho, com carne cozida e legumes]', '[FOTO: a Barbara montando o potinho dos animais dela antes da ceia]'), '<span><b>O que ajuda:</b></span>', '<span><b>O que eu faço:</b></span>'),
         'separar antes um <b>potinho só dele</b>, com o que pode, e avisar a família que <u>o petisco dele é aquele</u>.', 'separo um <b>potinho só deles</b> antes da ceia e aviso todo mundo que <u>o petisco é aquele</u>.')
c10 = rep(rep(cs[9], 'Se ele comer alguma coisa da mesa sem você ver e começar a vomitar, ficar quietinho ou com a barriga dura, <b>liga pro veterinário na hora.</b>',
              'Se ele comer algo da mesa e começar a vomitar, ficar quietinho ou com a barriga dura, <b>chame o veterinário na hora.</b>'), 'Não espera a <u>ceia</u> acabar.', 'Não espere a <u>ceia</u> acabar.')
c1 = rep(cs[0], '<div class="vaga" style="inset:0">', '<div class="vaga" style="inset:0;align-items:flex-end;padding:0 110px 220px">')
ceia = [c1, c2, c3, cs[3], c5, c6, cs[6], c8, c9, c10, closer('salvia', 'Mande para quem <b>sempre dá um pedacinho escondido</b> na sua família.', 'ceia')]

# ---------------- Nível premium: capas variadas e slides com foto ----------------
ID.update(calico='77c41306798860c20bbb46a3ed21e9f9', gat_escuro='b8afdf0bfc0c02606a74ced5d1b0531b', laranja='fa3c2581501d2f0224e7a0b94bde10bf',
          gat_asfalto='6d69ef5611438ad61726d641f2134e4d', estrada='2c20dbac587c30bc1e79d0d7f7b3aecd', husky='71fabb4b9fee14e9584ae30d070cc43f')
def vidro(cls, pos, miolo):
    return '<div class="vidro %s" style="%s;display:flex;flex-direction:column;gap:18px">%s</div>' % (cls, pos, miolo)
def foto_vidro(img, pos, cls, caixa, miolo):  # foto inteira + card de vidro
    return '<section class="s foto-s">%s%s\n  %s</section>' % (foto(img, pos), CW, vidro(cls, caixa, miolo))
def quadro(bg, img, pos, miolo, tx=TXE, rot=-1.5):  # foto emoldurada inclinada + texto embaixo
    return ('<section class="s %s">%s%s\n  <div class="redondo-foto redondo moldura-foto" style="background-image:url(/_blob/%s);background-position:%s;left:90px;top:170px;width:872px;height:600px;transform:rotate(%sdeg)"></div>\n  '
            '<div class="bloco" style="top:850px;display:flex;flex-direction:column;gap:26px">%s</div></section>') % (bg, tx, C, ID[img], pos, rot, miolo)
T = lambda t, px=84, cor='#F7F0E4': '<h2 class="titulo" style="margin:0;text-align:left;font-size:%dpx;color:%s">%s</h2>' % (px, cor, t)
P_ = lambda t, px=44, cor='#F7F0E4': '<p class="corpo" style="margin:0;font-size:%dpx;color:%s">%s</p>' % (px, cor, t)

fogos[0] = foto_vidro('retrato_preto', '30% 22%', '', 'left:70px;right:70px;bottom:120px;align-items:flex-start;background:rgba(247,240,228,.8)',
    '<span class="etiqueta">[a dúvida de todo réveillon]</span><p class="sub-gigante sub-gigante--escuro" style="font-size:54px;line-height:1.12">Se eu fizer carinho quando ele está com <b>medo dos fogos</b>,</p><p class="gigante gigante--escuro" style="font-size:132px">eu pioro?</p>')
fogos[4] = foto_vidro('vime', '50% 45%', 'vidro--escuro', 'left:70px;right:70px;bottom:120px',
    T('Antes da <span style="white-space:nowrap">meia-noite</span>', 80) + P_('Escolha um cantinho longe da rua, com a caminha, um pano com o seu cheiro e água. <b>Se ele preferir outro esconderijo, deixe.</b>', 42))
fogos[5] = ('<section class="s azulejo" style="color:#3B1E28">%s\n  <div class="card-foto" style="height:700px;background-image:url(/_blob/%s);background-position:50%% 22%%"><div class="tarja-card"><div class="bf-tarja"><span><b>Aqui em casa, na virada,</b></span></div></div></div>\n  '
            '<div class="bilhete" style="top:880px">[CONFIRMAR COM A BARBARA: o que ela faz com os gatos dela na virada]</div></section>') % (C, ID['b_jaleco'])
fogos[6] = quadro('vinho', 'gat_escuro', '50% 55%', T('Feche janelas e cortinas.', 96) + P_('Ligue a TV ou uma música em volume normal, para <b>abafar o estouro</b> lá fora.', 46))

tiles = [('b_retrato', '50% 22%'), ('calico', '40% 50%'), ('vime', '50% 50%'), ('gat_escuro', '50% 60%'), ('laranja', '45% 50%'), ('gat_asfalto', '50% 50%')]
levo[0] = ('<section class="s foto-s"><div style="position:absolute;inset:0;display:grid;grid-template-columns:1fr 1fr;grid-template-rows:repeat(3,1fr);gap:10px;background:#F7F0E4">%s</div>%s\n  %s</section>'
           % (''.join('<img src="/_blob/%s" alt="" style="width:100%%;height:100%%;min-height:0;object-fit:cover;display:block;object-position:%s">' % (ID[i], p) for i, p in tiles), CW,
              vidro('', 'left:90px;right:90px;top:50%;transform:translateY(-50%);align-items:center;text-align:center;gap:16px',
                    '<span class="etiqueta">[levo ou deixo?]</span><p class="gigante gigante--escuro" style="font-size:104px;line-height:1">Com 33 gatos em casa, como eu viajo?</p><p class="sub-gigante sub-gigante--escuro" style="font-size:44px">e o que eu digo para quem pergunta <b>se leva ou deixa</b></p>')))
levo[2] = foto_vidro('manta', '50% 40%', '', 'left:70px;right:70px;bottom:120px;background:rgba(247,240,228,.8)',
    T('Gato, na maioria das vezes, <u>prefere ficar</u>.', 80, '#653A47') + P_('A casa é o território dele, e trocar de lugar costuma estressar mais do que alguns dias sem você. <b>Alguém de confiança passando todo dia resolve.</b>', 40, '#3B1E28'))
levo[5] = quadro('vinho', 'estrada', '50% 60%', T('Vai para o litoral?', 104) + P_('Lá tem mais do mosquito que passa <b>o verme do coração</b>. Dá para prevenir, e a conversa com o veterinário é antes de ir.', 46), rot=1.5)

jaleco[0] = foto_vidro('b_jaleco', '50% 14%', 'vidro--escuro', 'left:70px;right:70px;bottom:120px;align-items:flex-start;gap:16px',
    '<span class="etiqueta">[confissão de veterinária]</span><p class="gigante" style="font-size:100px;line-height:1;text-shadow:none">Eu tenho síndrome do jaleco branco.</p><p class="sub-gigante" style="font-size:46px;text-shadow:none">e isso mudou <b>o jeito que eu vacino</b></p>')

VAGA_IA = '<div class="vaga" style="inset:0;align-items:flex-start;padding:230px 110px 0">%s</div>'
NATAL_POS='50% 30%'
NATAL_CAIXA='left:70px;right:70px;bottom:110px;align-items:flex-start;gap:12px;padding:40px 54px 46px;background:rgba(247,240,228,.92)'
ID.update(natal='d7ac8a079a9d9b6dcbff20d08d9d463b')
ceia[0] = foto_vidro('natal', NATAL_POS, '', NATAL_CAIXA,
    '<span class="etiqueta">[ceia de Natal]</span><p class="gigante gigante--escuro" style="font-size:112px;line-height:.98">Um pedacinho pode?</p>')
ceia[1] = ('<section class="s vinho">%s%s\n  <div class="vaga" style="left:90px;top:170px;width:900px;height:520px;border-radius:40px;outline-offset:-24px;align-items:center;padding:0 80px;transform:rotate(-1.5deg)">[FOTO IA 2: a reação dele ao ouvir “pode”]</div>\n  '
           '<div class="bloco" style="top:740px;display:flex;flex-direction:column;gap:20px"><p class="gigante" style="font-size:190px;line-height:.85;text-shadow:none">Pode.</p>'
           '<p class="gigante" style="font-size:62px;line-height:1.08;text-shadow:none">Eu também sou tutora, e na minha ceia <u style="text-decoration-thickness:5px;text-underline-offset:10px">eles ganham o deles</u>.</p><p class="corpo" style="margin:0;color:#F7F0E4;font-size:44px">Só precisa ser <b>o pedacinho certo</b>.</p></div></section>') % (TXE, C)
ceia[3] = foto_vidro('caes_perfil', '50% 35%', 'vidro--escuro', 'left:70px;right:70px;bottom:120px',
    T('O osso fica na mesa.', 100) + P_('Osso de peru e de frango, depois de cozido, <b>quebra em lasca</b>, e lasca machuca da boca até o intestino.', 44))
ceia[5] = quadro('creme', 'laranja', '50% 50%', T('A pele do peru e a gordura do pernil parecem <u>inofensivas</u>.', 76, '#653A47') + P_('Num dia de exagero, podem <b>inflamar o pâncreas</b>, e isso dói bastante.', 44, '#3B1E28'), tx=TX)

# ---------------- Revisão de layout (proporção, alinhamento, sobreposição) ----------------
def retrato(bg, img, pos, titulo, texto, lado='d', tpx=84):
    escuro = bg in ('vinho', 'ameixa')
    ct, cc, tx = ('#F7F0E4', '#F7F0E4', TXE) if escuro else (('#3B1E28', '#3B1E28', TX) if bg == 'salvia' else ('#653A47', '#3B1E28', TX))
    fx, tl, rot = (520, 80, 2) if lado == 'd' else (80, 600, -2)
    return ('<section class="s %s">%s%s\n  <div class="redondo-foto redondo moldura-foto" style="background-image:url(/_blob/%s);background-position:%s;left:%dpx;top:220px;width:480px;height:660px;box-sizing:border-box;transform:rotate(%sdeg)"></div>\n  '
            '<div style="position:absolute;z-index:3;left:%dpx;top:220px;width:400px;height:660px;display:flex;align-items:flex-end"><h2 class="titulo" style="text-align:left;font-size:%dpx;color:%s">%s</h2></div>\n  '
            '<p class="corpo" style="position:absolute;z-index:3;left:80px;right:80px;top:960px;font-size:46px;color:%s">%s</p></section>') % (bg, tx, C, ID[img], pos, fx, rot, tl, tpx, ct, titulo, cc, texto)
fogos[1] = retrato('vinho', 'b_retrato', '50% 20%', 'Eu vejo de outro jeito.', 'Muita gente ouviu que o carinho “reforça o medo”. Mas <b>medo é emoção</b>, e acolher não ensina ele a ter mais medo.')
levo[1] = retrato('creme', 'b_jaleco', '50% 20%', 'Aqui em casa,', '[CONFIRMAR COM A BARBARA: como ela resolve quando viaja, em uma ou duas frases]', 'e')
pos[6] = retrato('vinho', 'b_jaleco', '50% 20%', 'É raro.', 'Se acontecer, <b>me chame e vá ao hospital veterinário 24 horas mais próximo</b>. Não espere passar.', 'd', 120)
frutas[3] = retrato('creme', 'b_retrato', '50% 18%', 'No consultório,', 'o que eu mais vejo com fruta é <b>o pedaço grande, todo dia</b>. A ração já dá tudo o que ele precisa, e fruta tem açúcar.', 'e', 60)
vacinas[5] = retrato('salvia', 'b_jaleco', '50% 20%', 'Para escolher,', 'eu olho para a vida do gato: <b>se ele sai de casa</b>, se convive com outros gatos, se vai chegar gato novo.', 'd', 76)
rotulo[9] = retrato('vinho', 'b_retrato', '50% 20%', 'Todo tutor meu', 'sai da consulta com <b>um guia de ração</b>. Quer o seu? Me chame no direct 💌', 'e')

# texto justificado com buracos
pos[3] = pos[3].replace('class="bloco corpo justo"', 'class="bloco corpo"')
# card "Me chame" vazava: cards com altura natural, empilhados
def cardlist2(titulo, itens, escuro):
    bg, fg, ln = ('#653A47', '#F7F0E4', 'rgba(247,240,228,.25)') if escuro else ('#F7F0E4', '#3B1E28', 'rgba(101,58,71,.2)')
    li = ''.join('<li style="padding:11px 0;border-top:1.5px solid %s">%s</li>' % (ln, t) for t in itens)
    return ('<div style="box-sizing:border-box;padding:30px 34px;border-radius:32px;background:%s;color:%s">'
            '<p style="margin:0 0 14px;font:600 48px/1 Poppins,sans-serif">%s</p><ul style="margin:0;padding:0;list-style:none;font:400 33px/1.2 Poppins,sans-serif">%s</ul></div>') % (bg, fg, titulo, li)
pos[7] = ('<section class="s salvia">%s%s\n  <h2 class="bloco titulo" style="top:190px;text-align:left;font-size:80px;color:#3B1E28">Para lembrar na próxima vacina</h2>\n  '
          '<div style="position:absolute;z-index:2;left:80px;top:420px;width:560px;display:flex;flex-direction:column;gap:22px">%s%s</div>\n  '
          '<div class="vaga" style="left:670px;top:420px;width:330px;height:790px;border-radius:44px;font-size:28px;padding:40px"><span>[PRINT: o resumo que ela manda no WhatsApp depois da vacina, sem nome do paciente]</span></div></section>') % (
          TX, C, cardlist2('Normal', ['Dormir mais', 'Comer um pouco menos', 'Um <b>carocinho</b> no local', 'Dor no local'], False),
          cardlist2('Me chame', ['Inchaço no rosto ou no focinho', '<b>Placas</b> pelo corpo', 'Coceira forte', 'Dificuldade para respirar'], True))

# gato recortado em cima do título
jaleco[3] = jaleco[3].replace('style="width:880px;font-size:100px"', 'style="width:520px;font-size:84px"').replace('right:-30px;bottom:0;width:560px', 'right:-20px;bottom:0;width:480px')

# duas fotos desalinhadas e tarja colada nas bordas
frutas[4] = frutas[4].replace('left:550px;top:230px;width:450px;height:560px', 'left:550px;top:180px;width:450px;height:560px').replace(
    '<div class="bf-tarja bf-tarja--salvia"><span><b>O preparo é o que mais importa</b></span></div>', '<div class="bf-tarja bf-tarja--salvia" style="font-size:54px"><span><b>O preparo é o que mais importa</b></span></div>')
# tarja de duas linhas colada nas bordas
jaleco[8] = jaleco[8].replace('<div class="bf-tarja bf-tarja--salvia">', '<div class="bf-tarja bf-tarja--salvia" style="font-size:54px">')

# cartazes: título e lista no mesmo alinhamento
levo[4] = levo[4].replace('<h2 class="titulo" style="font-size:100px;text-align:center">', '<h2 class="titulo" style="font-size:100px;text-align:left">')
rotulo[7] = rotulo[7].replace('<h2 class="titulo" style="font-size:92px;text-align:center">6. Quanto de proteína</h2>', '<h2 class="titulo" style="font-size:92px;text-align:left">Quanto de proteína</h2>')
assert 'text-align:left">Quanto de' in rotulo[7] and 'width:520px' in jaleco[3]

# patas atrás do texto
rotulo[3] = rotulo[3].replace('right:-120px;bottom:120px;width:420px', 'right:-140px;bottom:-110px;width:420px')
ceia[2] = ceia[2].replace('right:-120px;top:120px;width:420px', 'right:-170px;top:-130px;width:420px').replace('left:-150px;bottom:260px;width:380px;height:380px', 'left:-170px;bottom:-120px;width:380px;height:380px')

# V3/V4/V5: número sempre na mesma altura ao deslizar
for i in (2, 3, 4):
    vacinas[i] = vacinas[i].replace('<div class="miolo" style="align-items:center;text-align:center">', '<div class="miolo" style="align-items:center;text-align:center;justify-content:flex-start;top:400px">')

# bilhete no eixo do card
for lst in (jaleco, frutas, levo, fogos):
    for i, sl in enumerate(lst):
        lst[i] = sl.replace('<div class="bilhete" style="top:', '<div class="bilhete" style="left:120px;top:')


# ---------------- Rodada 3: explicação do jaleco, gato novo e finais sem CTA ----------------
ID.update(gato_cadeira='da79205ff07801dc95d8f785548fa4b1')
def fecho_valor(bg, etiqueta, texto, palavra):  # último slide: só o valor que fica, sem pedir nada
    escuro = bg in ('ameixa', 'vinho')
    cor = '#F7F0E4' if escuro else '#653A47'
    return ('<section class="s %s">%s<p class="fundo-palavra borrado" aria-hidden="true" style="left:-40px;bottom:-40px;opacity:.08">%s</p>%s\n  '
            '<div style="position:absolute;z-index:2;left:90px;right:90px;top:50%%;transform:translateY(-50%%);display:flex;flex-direction:column;align-items:flex-start;gap:40px"><span class="etiqueta">%s</span>\n  '
            '<p class="e8-texto" style="position:static;transform:none;margin:0;color:%s;font-size:80px;line-height:1.16">%s</p></div></section>') % (bg, TXE if escuro else TX, palavra, C, etiqueta, cor, texto)

explica = ('<section class="s ameixa">%s<p class="fundo-palavra borrado" aria-hidden="true" style="left:-40px;bottom:-40px;opacity:.1">jaleco</p>%s\n  '
           '<div class="miolo" style="align-items:flex-start;gap:36px"><span class="etiqueta">o que é</span>\n  '
           '<p class="gigante" style="font-size:104px;line-height:.98;text-shadow:none">Síndrome do jaleco branco</p>\n  '
           '<p class="corpo" style="color:#F7F0E4;font-size:48px">É quando a pressão sobe <b>só no consultório</b>, pelo nervoso de estar ali. Em casa, ela fica normal.</p>\n  '
           '<p class="corpo" style="color:#D9C2C6;font-size:48px;padding-top:30px;border-top:2px solid rgba(247,240,228,.25)">Com eles acontece parecido: no veterinário, <b style="color:#F7F0E4">o coração acelera e a temperatura pode subir</b> só de medo.</p></div></section>') % (TXE, C)
jaleco[3] = quadro('vinho', 'gato_cadeira', '50% 55%', T('Na minha consulta, a luz fica baixa e toca música.', 76) + P_('Se o gato quiser subir na mesa, <b>ele sobe</b>.', 44)).replace('top:170px;width:872px;height:600px', 'top:160px;width:872px;height:540px').replace('<div class="bloco" style="top:850px;', '<div class="bloco" style="top:770px;')
jaleco.insert(2, explica)
jaleco[-1] = fecho_valor('vinho', 'o que fica', 'Um paciente que sai calmo de uma consulta <b>chega mais calmo na próxima</b>.', 'coragem')
pos[-1] = fecho_valor('ameixa', 'o que fica', 'Quietinho por um ou dois dias é normal. <b>Inchaço no rosto ou falta de ar, não.</b>', 'filhote')
frutas[-1] = fecho_valor('creme', 'o que fica', 'Fruta é petisco, não refeição: <b>pedacinho pequeno</b>, sem caroço e sem semente.', 'sofá')
levo[-1] = fecho_valor('ameixa', 'o que fica', 'Gato costuma preferir a casa. Cachorro costuma preferir <b>você</b>.', 'mala')
fogos[-1] = fecho_valor('creme', 'o que fica', 'Acolher não piora o medo. <b>O que ajuda é você calmo por perto.</b>', 'virada')
vacinas[-1] = fecho_valor('salvia', 'o que fica', 'A vacina certa é a que combina com <b>a vida que o gato leva</b>.', 'gato')
ceia[-1] = fecho_valor('salvia', 'o que fica', 'Na ceia, o carinho é <b>o potinho certo</b>, separado antes de a família sentar.', 'ceia')
rotulo[9] = rotulo[9].replace('</b>. Quer o seu? Me chame no direct 💌', '</b>, para ler o rótulo com calma em casa.')
assert 'direct' not in rotulo[9] and len(jaleco) == 11

# ---------------- O que ele tenta te dizer (refeito: estilo dos guias, sem meme, registro formal) ----------------
ID.update(laranja_cima='d12d1b4c2c0675abb85ce6654e4a71e3', cama_azul='23d0a8d654c3edf2602bcc3842a37ee7', goldens='6c3147df3d1a6c8441d9f842aa2bb40c', husky='71fabb4b9fee14e9584ae30d070cc43f')
diz = [
 foto_vidro('laranja_cima', '50% 30%', '', 'left:70px;right:70px;bottom:120px;align-items:flex-start;gap:14px;background:rgba(247,240,228,.88)',
    '<span class="etiqueta">[todos os dias]</span><p class="gigante gigante--escuro" style="font-size:108px;line-height:.98">O que ele tenta te dizer</p><p class="sub-gigante sub-gigante--escuro" style="font-size:46px">sem dizer <b>uma palavra</b></p>'),
 retrato('creme', 'b_retrato', '50% 20%', 'Na consulta,', 'antes de examinar, eu observo: como ele entra na sala, onde prefere ficar, para onde olha. <b>O corpo conta muita coisa antes de qualquer exame.</b>', 'e', 76),
 quadro('vinho', 'cama_azul', '50% 50%', T('A piscada lenta', 96) + P_('Quando o gato olha para você e fecha os olhos devagar, ele está tranquilo ao seu lado. <b>Experimente responder do mesmo jeito.</b>', 44)),
 foto_vidro('quintal', '50% 60%', 'vidro--escuro', 'left:70px;right:70px;top:170px',
    T('Rabo abanando nem sempre é alegria.', 80) + P_('Rabo alto, rígido e com movimento curto, junto de um corpo tenso, pode ser alerta. <b>Observe o corpo inteiro.</b>', 42)),
 quadro('creme', 'goldens', '50% 55%', T('Barriga para cima', 92, '#653A47') + P_('Nem sempre é convite para carinho. Muitas vezes, <b>é sinal de que ele se sente seguro</b> ali.', 44, '#3B1E28'), tx=TX, rot=1.5),
 foto_vidro('husky', '50% 45%', '', 'left:70px;right:70px;bottom:120px;background:rgba(247,240,228,.88)',
    T('Bocejo e lambida no focinho', 84, '#653A47') + P_('Fora de hora, sem sono e sem comida por perto, <b>costumam indicar desconforto</b> ou ansiedade.', 42, '#3B1E28')),
 '<section class="s ameixa">%s<p class="fundo-palavra borrado" aria-hidden="true" style="left:-40px;bottom:-40px;opacity:.1">silêncio</p>%s\n  <div class="miolo" style="align-items:center;text-align:center;gap:44px"><p class="etiqueta">o sinal mais discreto</p>\n  <p class="frase" style="font-size:96px">O silêncio <b>também fala</b>.</p>\n  <p class="corpo" style="max-width:860px;color:#F7F0E4">Se esconder, ficar quieto ou deixar de comer pode ser sinal de dor. <b>No gato, principalmente.</b></p></div></section>' % (TXE, C),
 '<section class="s salvia">%s%s%s\n  <h2 class="bloco titulo" style="top:280px;text-align:left;font-size:76px;color:#3B1E28">Para observar em casa</h2>\n  %s</section>' % (TX, C, SAVE, checklist('O que cada sinal diz',
    ['Piscada lenta: <b>tranquilidade</b>', 'Barriga para cima: <b>segurança</b>', 'Rabo rígido e corpo tenso: <b>alerta</b>', 'Bocejo e lambida fora de hora: <b>desconforto</b>', 'Esconder-se e parar de comer: <b>pode ser dor</b>'], 420)),
 fecho_valor('vinho', 'o que fica', 'Quem convive com ele todos os dias percebe primeiro. <b>Uma mudança no jeito dele já é uma informação importante.</b>', 'sinais'),
]

# ---------------- Rodada 4: texto do jaleco reescrito pela Barbara (WhatsApp 18/12) ----------------
jaleco[1] = rep(rep(jaleco[1], '<h2 class="titulo" style="text-align:left;font-size:100px">Quando eu vou ao médico, mesmo calma, <u>a minha pressão sobe</u>.</h2>',
    '<h2 class="titulo" style="text-align:left;font-size:84px">Quando vou ao médico, mesmo me sentindo tranquila, <u>minha pressão resolve subir</u>.</h2>'),
    '<p class="corpo">Vários médicos já me disseram que <b>é o jaleco</b>.</p>',
    '<p class="corpo">E não foi uma ou duas vezes! Já ouvi de vários médicos que isso pode ser <b>a famosa síndrome do jaleco branco</b>.</p>')
jaleco[2] = ('<section class="s ameixa">%s<p class="fundo-palavra borrado" aria-hidden="true" style="left:-40px;bottom:-40px;opacity:.1">jaleco</p>%s\n  '
           '<div class="miolo" style="align-items:flex-start;gap:34px"><span class="etiqueta">mas afinal,</span>\n  '
           '<p class="gigante" style="font-size:92px;line-height:1;text-shadow:none">O que é a síndrome do jaleco branco?</p>\n  '
           '<p class="corpo" style="color:#F7F0E4;font-size:46px">É quando a pressão arterial fica <b>mais alta no consultório médico</b>, mas apresenta valores normais fora daquele ambiente.</p>\n  '
           '<p class="corpo" style="color:#D9C2C6;font-size:46px;padding-top:30px;border-top:2px solid rgba(247,240,228,.25)">E sabe o que é interessante? <b style="color:#F7F0E4">Com nossos pacientes também podem acontecer respostas parecidas!</b></p></div></section>') % (TXE, C)
jaleco[3] = rep(jaleco[3], 'Orelha para trás, olho arregalado, corpo encolhido, rabo escondido. <b>Ele está com medo e tentando se proteger.</b>',
    'Orelhinhas para trás, olhos arregalados, corpo encolhido, rabinho escondido... <b>São alguns dos sinais que podem indicar medo ou desconforto.</b>')
jaleco[4] = quadro('vinho', 'gato_cadeira', '50% 55%', T('Durante a consulta, quando necessário,', 72) + P_('diminuímos o tom de voz, deixamos a iluminação mais suave e colocamos uma musiquinha tranquila. <b>Deixo os pacientes subirem na mesa e no computador: o consultório passa a ser deles.</b>', 40)).replace(
    'top:170px;width:872px;height:600px', 'top:160px;width:872px;height:520px').replace('<div class="bloco" style="top:850px;', '<div class="bloco" style="top:745px;')
jaleco[5] = rep(rep(rep(jaleco[5], '<h2 class="titulo" style="font-size:108px">E tem <u>petisco</u>.</h2>', '<h2 class="titulo" style="font-size:78px">E, claro, quando possível, também temos <u>petiscos</u>!</h2>'),
    '<p class="corpo" style="text-align:center;margin-top:30px;font-size:46px">Muita gente me fala: “Doutora, não precisa, ela é de boa pra vacina.”</p>',
    '<p class="corpo" style="text-align:center;margin-top:30px;font-size:42px">Mesmo quando o tutor comenta que o paciente é supertranquilo para vacinar, gosto de utilizar <b>estratégias de distração e reforço positivo</b>.</p>'),
    '<p class="fecho" style="text-align:center;margin-top:30px;color:#653A47">Eu sei. Mas eu quero.</p>',
    '<p class="fecho" style="text-align:center;margin-top:30px;font-size:46px;color:#653A47">Afinal, se podemos tornar aquele momento mais agradável, por que não?</p>')
jaleco[6] = rep(rep(jaleco[6], '<span>Enquanto ele come,</span><span><b>eu aplico</b></span>', '<span>Enquanto ele aproveita o petisco,</span><span><b>eu aproveito para vacinar!</b></span>').replace('<div class="bf-tarja"><span>Enquanto ele aproveita', '<div class="bf-tarja" style="font-size:44px"><span>Enquanto ele aproveita'),
    'E ele nem sente. Eu até brinco que a enfermeira podia me dar <b>um chocolate</b> quando é a minha vez.', 'Muitas vezes, o paciente fica tão envolvido com a comidinha que <b>mal reage à aplicação</b>.')
jaleco[8] = '<section class="s salvia">%s%s%s\n  <h2 class="bloco titulo" style="top:260px;text-align:left;font-size:80px;color:#3B1E28">Antes da próxima consulta</h2>\n  %s</section>' % (TX, C, SAVE, checklist('Para ele chegar mais calmo', [
    'Deixe a caixa de transporte <b>aberta na sala</b> alguns dias antes, com um paninho com cheiro de casa.',
    'Experimente <b>feromônios sintéticos</b> (há versões para cão e para gato).',
    'Em alguns casos, podem ser recomendados <b>ansiolíticos</b> antes da consulta, como trazodona ou gabapentina, <b>sempre com orientação veterinária</b>.'], 470))
jaleco[8] = jaleco[8].replace('font:400 40px/1.28', 'font:400 36px/1.26')

# ---- Rodada 5: certificado de coragem real no slide 10 do jaleco ----
ID.update(certificado='bd951599ddc98803751df8eb678f0040')
jaleco[9] = ('<section class="s vinho">%s%s\n  <div class="grupo-topo"><div class="bf-tarja bf-tarja--salvia" style="font-size:58px"><span>No fim, todo paciente ganha</span><span><b>um certificado de coragem</b> 🏅</span></div></div>\n  '
             '<img src="/_blob/%s" alt="" style="position:absolute;z-index:2;left:80px;top:480px;width:920px;height:650px;object-fit:cover;border-radius:18px;transform:rotate(-2deg);box-shadow:0 30px 60px rgba(20,6,12,.45)"></section>') % (TXE, C, ID['certificado'])

out = {}
out['dez-09-jaleco-branco'] = board('dez-09-jaleco-branco', 'Eu tenho síndrome do jaleco branco', jaleco)
out['dez-01-pos-vacina'] = board('dez-01-pos-vacina', 'Sabe quando você toma a vacina da gripe?', pos)
out['dez-02-frutas-pode'] = board('dez-02-frutas-pode', 'Ele te olha comendo melancia', frutas)
out['carrossel-ceia-de-natal'] = board('carrossel-ceia-de-natal', 'Ceia de Natal: um pedacinho pode?', ceia, helm)
out['dez-10-levo-ou-deixo'] = board('dez-10-levo-ou-deixo', 'Levo ele ou deixo em casa?', levo)
out['dez-08-vacinas-do-gato'] = board('dez-08-vacinas-do-gato', 'V3, V4 ou V5: qual o seu gato precisa?', vacinas)
out['dez-11-fogos'] = board('dez-11-fogos', 'Carinho na hora dos fogos', fogos)
out['dez-05-rotulo-da-racao'] = board('dez-05-rotulo-da-racao', 'Doutora, eu dou uma ração boa', rotulo)
out['dez-12-o-que-ele-tenta-dizer'] = board('dez-12-o-que-ele-tenta-dizer', 'O que ele tenta te dizer', diz)
for k, v in out.items(): print(k, v)
