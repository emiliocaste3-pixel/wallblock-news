# "Questions and suggestions" in the footer: Emilio's form (his file "Wallblock-News-Formulario-para-Claude.html"), in 7 languages.
# It stores nothing: it prepares an email draft in the visitor's own mail app, addressed to the site's contact email (site.contact,
# wallblocknews@gmail.com by default). Runs after patch_fed.py, edits build/host_index_final.html in place.
import os as _os
D=_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))+'/'
s=open(D+'build/host_index_final.html',encoding='utf8').read()
def rep(old,new,n=1):
    global s
    c=s.count(old); assert c==n,(c,n,old[:100]); s=s.replace(old,new)

CSS='''
/* ---- footer: questions and suggestions ---- */
#wb-feedback-open{display:inline-flex;align-items:center;gap:6px;min-height:40px}
.sf .row2{align-items:center}
.sf .row2 a,.sf .row2 button.lk{display:inline-flex;align-items:center;min-height:40px}
#wb-feedback-dialog{width:min(440px,calc(100% - 22px));max-height:88dvh;overflow:auto;padding:16px;border:2px solid var(--accent);border-radius:14px;color:var(--text);background:var(--card);text-align:left}
#wb-feedback-dialog::backdrop{background:rgba(0,0,0,.65)}
#wb-feedback-dialog h2{margin:0;font-size:1.15rem}
.wb-fb-head{display:flex;align-items:center;justify-content:space-between;gap:10px}
.wb-fb-head .tab{margin:0}
#wb-feedback-intro,#wb-feedback-direct{margin:8px 0;font-size:.9rem;line-height:1.45;color:var(--text)}
#wb-feedback-direct a{color:var(--accent);font-weight:700}
#wb-feedback label{display:block;margin:9px 0;font-size:.91rem}
#wb-feedback input,#wb-feedback select,#wb-feedback textarea{display:block;width:100%;min-height:40px;margin-top:4px;border:1px solid var(--line);border-radius:8px;padding:8px;background:var(--bg);color:var(--text);font:inherit}
#wb-feedback textarea{min-height:90px;resize:vertical}
#wb-feedback-status{margin:8px 0;font-size:.83rem;color:var(--muted)}
#wb-feedback-preview{white-space:pre-wrap;overflow-wrap:anywhere;margin:8px 0;padding:8px;border:1px dashed var(--line);border-radius:8px;font:inherit;font-size:.85rem}
#wb-feedback-preview[hidden],#wb-send-draft[hidden]{display:none!important}
#wb-send-draft{display:inline-flex;margin-top:4px;text-decoration:none}
'''
rep('</style>\n<div class="bov" id="bov"',CSS+'</style>\n<div class="bov" id="bov"')

JS=r'''
/* ===== footer: questions and suggestions (form -> email draft) ===== */
var FBT={
en:{btn:"Questions and suggestions",intro:"If you have a question, want to suggest an improvement or spotted a mistake, you can write from this form. Emilio Castellot, founder of WallBlock News, will read your message personally.",direct:"Prefer to write directly?",topic:"Topic",t1:"Question",t2:"Suggestion",t3:"Problem with the website",t4:"Problem with the app",email:"Your email so we can reply",msg:"Your message",prev:"Preview message",s0:"Write your message here and send it from your email app.",short:"Write a message of at least five characters.",ready:"Your draft is ready. Open it and press Send in your email app.",open:"Open email draft",close:"Close",subj:"Subject",to:"Reply to",rl:"Email to reply to"},
es:{btn:"Preguntas y sugerencias",intro:"Si tienes una consulta, quieres proponer una mejora o has detectado un error, puedes escribir desde este formulario. Emilio Castellot, fundador de WallBlock News, atenderá personalmente tu mensaje.",direct:"¿Prefieres escribirle directamente?",topic:"Tema",t1:"Pregunta",t2:"Sugerencia",t3:"Problema con la web",t4:"Problema con la app",email:"Tu correo para responderte",msg:"Tu mensaje",prev:"Previsualizar mensaje",s0:"Prepara tu mensaje aquí y envíalo desde tu aplicación de correo.",short:"Escribe un mensaje de al menos cinco caracteres.",ready:"Tu borrador está listo. Ábrelo y pulsa Enviar en tu aplicación de correo.",open:"Abrir borrador de correo",close:"Cerrar",subj:"Asunto",to:"Responder a",rl:"Correo para responder"},
fr:{btn:"Questions et suggestions",intro:"Si vous avez une question, une idée d’amélioration ou si vous avez repéré une erreur, écrivez-nous avec ce formulaire. Emilio Castellot, fondateur de WallBlock News, lira personnellement votre message.",direct:"Vous préférez lui écrire directement ?",topic:"Sujet",t1:"Question",t2:"Suggestion",t3:"Problème avec le site",t4:"Problème avec l’appli",email:"Votre e-mail pour vous répondre",msg:"Votre message",prev:"Aperçu du message",s0:"Préparez votre message ici et envoyez-le depuis votre application de messagerie.",short:"Écrivez un message d’au moins cinq caractères.",ready:"Votre brouillon est prêt. Ouvrez-le et appuyez sur Envoyer dans votre application de messagerie.",open:"Ouvrir le brouillon",close:"Fermer",subj:"Objet",to:"Répondre à",rl:"E-mail pour répondre"},
it:{btn:"Domande e suggerimenti",intro:"Se hai una domanda, vuoi proporre un miglioramento o hai notato un errore, puoi scrivere da questo modulo. Emilio Castellot, fondatore di WallBlock News, leggerà personalmente il tuo messaggio.",direct:"Preferisci scrivergli direttamente?",topic:"Argomento",t1:"Domanda",t2:"Suggerimento",t3:"Problema con il sito",t4:"Problema con l’app",email:"La tua email per risponderti",msg:"Il tuo messaggio",prev:"Anteprima del messaggio",s0:"Prepara qui il messaggio e invialo dalla tua app di posta.",short:"Scrivi un messaggio di almeno cinque caratteri.",ready:"La bozza è pronta. Aprila e premi Invia nella tua app di posta.",open:"Apri la bozza di email",close:"Chiudi",subj:"Oggetto",to:"Rispondi a",rl:"Email per rispondere"},
pt:{btn:"Perguntas e sugestões",intro:"Se tem uma dúvida, quer propor uma melhoria ou detetou um erro, pode escrever através deste formulário. Emilio Castellot, fundador da WallBlock News, lerá pessoalmente a sua mensagem.",direct:"Prefere escrever-lhe diretamente?",topic:"Assunto",t1:"Pergunta",t2:"Sugestão",t3:"Problema com o site",t4:"Problema com a app",email:"O seu email para lhe responder",msg:"A sua mensagem",prev:"Pré-visualizar mensagem",s0:"Prepare aqui a sua mensagem e envie-a a partir da sua aplicação de email.",short:"Escreva uma mensagem com pelo menos cinco caracteres.",ready:"O rascunho está pronto. Abra-o e prima Enviar na sua aplicação de email.",open:"Abrir rascunho de email",close:"Fechar",subj:"Assunto",to:"Responder a",rl:"Email para responder"},
zh:{btn:"问题与建议",intro:"如果你有疑问、想提出改进建议或发现了错误，可以通过此表单留言。WallBlock News 创始人 Emilio Castellot 会亲自阅读你的留言。",direct:"想直接写邮件给他？",topic:"主题",t1:"问题",t2:"建议",t3:"网站问题",t4:"应用问题",email:"用于回复你的邮箱",msg:"你的留言",prev:"预览留言",s0:"在此写好留言，再用你的邮件应用发送。",short:"请至少输入五个字符。",ready:"草稿已准备好。打开后在邮件应用中点击发送。",open:"打开邮件草稿",close:"关闭",subj:"主题",to:"回复至",rl:"用于回复的邮箱"},
ko:{btn:"문의 및 제안",intro:"궁금한 점이 있거나 개선 제안, 오류 제보가 있다면 이 양식으로 보내 주세요. WallBlock News 창립자 Emilio Castellot이 직접 읽겠습니다.",direct:"직접 메일을 보내시겠어요?",topic:"주제",t1:"질문",t2:"제안",t3:"웹사이트 문제",t4:"앱 문제",email:"답변받을 이메일",msg:"메시지",prev:"메시지 미리보기",s0:"여기서 메시지를 작성한 뒤 메일 앱에서 보내세요.",short:"메시지는 5자 이상 입력하세요.",ready:"초안이 준비되었습니다. 열어서 메일 앱에서 보내기를 누르세요.",open:"메일 초안 열기",close:"닫기",subj:"제목",to:"답장 받을 주소",rl:"답장받을 이메일"}};
function fbt(k){var d=FBT[typeof LANG!=="undefined"?LANG:"en"]||FBT.en;return d[k]||FBT.en[k]}
function fbMail(){var c=(typeof S!=="undefined"&&S&&S.site&&S.site.contact)||"";return /@/.test(c)&&!/^https?:/i.test(c)?String(c).trim():"wallblocknews@gmail.com"}
function fbOpen(){var dlg=document.getElementById("wb-feedback-dialog"),em=fbMail();
 if(!dlg){dlg=document.createElement("dialog");dlg.id="wb-feedback-dialog";dlg.setAttribute("aria-labelledby","wb-feedback-title");dlg.setAttribute("data-notr","");document.body.appendChild(dlg)}
 dlg.innerHTML='<div class="wb-fb-head"><h2 id="wb-feedback-title">'+esc(fbt("btn"))+'</h2><button type="button" class="tab" id="wb-fb-close" aria-label="'+esc(fbt("close"))+'">'+esc(fbt("close"))+'</button></div>'
 +'<p id="wb-feedback-intro">'+esc(fbt("intro"))+'</p><p id="wb-feedback-direct">'+esc(fbt("direct"))+' <a href="mailto:'+esc(em)+'">'+esc(em)+'</a></p>'
 +'<form id="wb-feedback" aria-describedby="wb-feedback-intro"><label>'+esc(fbt("topic"))+'<select name="topic"><option value="1">'+esc(fbt("t1"))+'</option><option value="2">'+esc(fbt("t2"))+'</option><option value="3">'+esc(fbt("t3"))+'</option><option value="4">'+esc(fbt("t4"))+'</option></select></label>'
 +'<label>'+esc(fbt("email"))+'<input type="email" name="email" autocomplete="email" maxlength="254" required></label>'
 +'<label>'+esc(fbt("msg"))+'<textarea name="message" minlength="5" maxlength="1500" required></textarea></label>'
 +'<button type="submit" class="tab pri" id="wb-feedback-submit">'+esc(fbt("prev"))+'</button><p id="wb-feedback-status" role="status">'+esc(fbt("s0"))+'</p><pre id="wb-feedback-preview" hidden></pre><a class="tab pri" id="wb-send-draft" hidden>'+esc(fbt("open"))+'</a></form>';
 var form=dlg.querySelector("#wb-feedback");
 dlg.querySelector("#wb-fb-close").onclick=function(){if(dlg.close)dlg.close();else dlg.removeAttribute("open")};
 form.addEventListener("submit",function(ev){ev.preventDefault();var f=new FormData(form),topic=fbt("t"+f.get("topic")),from=String(f.get("email")||"").trim(),text=String(f.get("message")||"").trim(),st=dlg.querySelector("#wb-feedback-status");
  if(text.length<5){st.textContent=fbt("short");return}
  var pv=dlg.querySelector("#wb-feedback-preview");pv.textContent=fbt("subj")+": "+topic+" · WallBlock News\n"+fbt("to")+": "+from+"\n\n"+text;pv.hidden=false;
  var dr=dlg.querySelector("#wb-send-draft");dr.href="mailto:"+em+"?subject="+encodeURIComponent("[WallBlock News] "+topic)+"&body="+encodeURIComponent(text+"\n\n"+fbt("rl")+": "+from);dr.hidden=false;st.textContent=fbt("ready")});
 if(dlg.showModal){try{dlg.showModal()}catch(e){dlg.setAttribute("open","")}}else dlg.setAttribute("open","")}
var _siteFoot0=siteFoot;siteFoot=function(){var r=_siteFoot0.apply(this,arguments);try{var row=document.querySelector("#sitefoot .row2");if(row&&!row.querySelector("#wb-feedback-open")){var b=document.createElement("button");b.type="button";b.className="lk";b.id="wb-feedback-open";b.setAttribute("aria-haspopup","dialog");b.setAttribute("data-notr","");b.innerHTML='<span aria-hidden="true">✉</span> '+esc(fbt("btn"));b.onclick=fbOpen;row.appendChild(b)}}catch(e){}return r};
try{siteFoot()}catch(e){}
'''
rep('</body></html>','<script>'+JS+'</script>\n<!-- WallBlock build v205 -->\n</body></html>')
open(D+'build/host_index_final.html','w',encoding='utf8').write(s)
print('contact patch OK',len(s))
